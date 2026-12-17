import argparse
import collections
import json
import logging
import os
import re
import subprocess
import sys
import importlib
from os import path
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.parse import urlparse, urlunparse

import xml.etree.ElementTree as ET

from logging_conf import set_logging


logger = logging.getLogger(__name__)

sitemap_url = 'https://www.analog.com/media/en/en-pdf-sitemap.xml'
sitemap_file = 'en-pdf-sitemap.xml'
index_file = 'index.json'
max_workers = 8
max_docling_workers = 4
cutoff_date = "2008-12-00"
include_paths = ["/data-sheets/"]
blacklist = [
    "max25086-89.pdf",
    "adsp-cm402f_cm403f_cm407f_cm408f_cm409f.pdf",
    "ad976_976a",
]

# Set to non-empty to only process those
allowlist = [
]

_BACKENDS = {
    'dlparse_v4': None,
    'dlparse_v1': 'docling.backend.docling_parse_backend.DoclingParseDocumentBackend',
    'pypdfium2':  'docling.backend.pypdfium2_backend.PyPdfiumDocumentBackend',
}


def _make_converter(backend: str):
    from docling.document_converter import DocumentConverter, PdfFormatOption
    from docling.datamodel.base_models import InputFormat

    cls_path = _BACKENDS[backend]
    if cls_path is None:
        return DocumentConverter()
    module_name, class_name = cls_path.rsplit('.', 1)
    backend_cls = getattr(importlib.import_module(module_name), class_name)
    return DocumentConverter(
        format_options={InputFormat.PDF: PdfFormatOption(backend=backend_cls)}
    )


class Sitemap2MD:
    def __init__(self, browser=False) -> None:
        self.browser = browser
        self.urls_sitemap = {}
        self.urls_pending = {}
        self.pdfs_pendings = []

    def do(self):
        self._get_sitemap()
        self._process_sitemap()
        self._filter_up_to_date()
        self._filter_blacklist()
        self._filter_single()
        self._fetch_pdfs(browser=self.browser)
        self._docling_pdfs()
        write_index()

    def _get_sitemap(self):
        """Download the sitemap XML."""
        if not path.exists(sitemap_file):
            logger.info(f'sitemap: downloading {sitemap_url}')
            subprocess.run(
                ['wget', '-q', sitemap_url, '-O', sitemap_file],
                check=True,
            )
        else:
            logger.info(f'sitemap: {sitemap_file} already exists, skipped download')

    def _process_sitemap(self) -> None:
        """Fetch a single sitemap and extract URLs."""
        try:
            tree = ET.parse('en-pdf-sitemap.xml')
            root = tree.getroot()

            if root.tag.endswith('urlset'):
                self._process_urlset(root)
            else:
                logger.warning(f'Unknown sitemap format in {sitemap_file}')

        except ET.ParseError as exc:
            logger.warning(f'Failed to parse sitemap XML {sitemap_file}: {exc}')

    def _get_namespace(self, root: ET.Element) -> str:
        """Extract the namespace from the XML root element."""
        if root.tag.startswith('{'):
            end = root.tag.find('}')
            if end > 0:
                return root.tag[1:end]

    def _normalize_url(self, url: str) -> str:
        """Normalize URL for better matching (remove trailing slash, etc.)."""
        return urlunparse(
            urlparse(url)._replace(params='', query='', fragment='')
        )

    def _process_urlset(self, root: ET.Element) -> None:
        """Process a urlset and extract URLs."""
        namespace = self._get_namespace(root)

        for url in root.findall(f'.//{{{namespace}}}url'):
            loc_elem = url.find(f'{{{namespace}}}loc')
            lastmod = url.find(f'{{{namespace}}}lastmod')
            if (loc_elem is not None and loc_elem.text and
                lastmod is not None and lastmod.text):
                # ISO 8601 is lexicographically ordered
                if lastmod.text.strip() < cutoff_date:
                    continue
                if not any(path_ in loc_elem.text for path_ in include_paths):
                    continue
                self.urls_sitemap[self._normalize_url(loc_elem.text.strip())] = lastmod.text.strip()

        logger.info(f"urlset: {len(self.urls_sitemap.keys())} items newer than {cutoff_date}")

    def _filter_up_to_date(self):
        up_to_date = 0
        already_fetched = 0

        for url, lastmod in self.urls_sitemap.items():
            parsed = urlparse(url)
            local_path = Path(parsed.path.lstrip('/'))
            md_path = local_path.with_suffix('.md')

            if md_path.exists():
                first_line = md_path.read_text().split('\n', 1)[0]
                stored_lastmod = self._parse_lastmod_comment(first_line)
                if stored_lastmod == lastmod:
                    logger.debug(f'  {md_path} (up-to-date)')
                    up_to_date += 1
                    continue

            if local_path.exists():
                logger.debug(f'  {local_path} (cached)')
                self.pdfs_pendings.append((local_path, lastmod))
                already_fetched += 1
                continue

            self.urls_pending[url] = lastmod

        logger.info(f'date filter: {up_to_date} up-to-date, {already_fetched} cached, {len(self.urls_pending)} to fetch')

    @staticmethod
    def _parse_lastmod_comment(line: str):
        """Extract lastmod value from <!-- lastmod ... --> comment."""
        line = line.strip()
        if line.startswith('<!-- lastmod ') and line.endswith(' -->'):
            return line[len('<!-- lastmod '):-len(' -->')]
        return None

    def _fetch_pdfs(self, browser=False):
        """Download PDFs."""
        if browser:
            self._fetch_pdfs_browser()
        else:
            self._fetch_pdfs_wget()

    def _fetch_pdfs_browser(self):
        """Download PDFs using curl_cffi with browser TLS impersonation.
        Bypasses Akami firewall by matching Firefox's TLS fingerprint.
        Each thread gets its own session (curl_cffi is not thread-safe)."""
        from curl_cffi import requests as cffi_requests

        logger.info(f'browser: fetching {len(self.urls_pending)} PDFs')

        def _fetch_one(url, lastmod):
            parsed = urlparse(url)
            local_path = Path(parsed.path.lstrip('/'))
            local_path.parent.mkdir(parents=True, exist_ok=True)

            session = cffi_requests.Session(impersonate='firefox')
            try:
                r = session.get(url, timeout=30)
                if r.status_code == 200 and r.content[:4] == b'%PDF':
                    local_path.write_bytes(r.content)
                    logger.info(f'Downloaded {url} -> {local_path}')
                    return local_path
                else:
                    logger.warning(f'Failed {url}: status={r.status_code}')
                    return None
            except Exception as exc:
                logger.warning(f'Failed {url}: {exc}')
                return None
            finally:
                session.close()

        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            futures = {
                executor.submit(_fetch_one, url, lastmod): (url, lastmod)
                for url, lastmod in self.urls_pending.items()
            }
            for future in as_completed(futures):
                url, lastmod = futures[future]
                try:
                    pdf_path = future.result()
                    if pdf_path is not None:
                        self.pdfs_pendings.append((pdf_path, lastmod))
                except Exception as exc:
                    logger.warning(f'Error fetching {url}: {exc}')

    def _fetch_pdfs_wget(self):
        """Download PDFs using wget (parallel)."""
        def _fetch_one(url: str, lastmod: str):
            parsed = urlparse(url)
            local_path = Path(parsed.path.lstrip('/'))
            local_path.parent.mkdir(parents=True, exist_ok=True)

            logger.info(f'Downloading {url}')
            result = subprocess.run(
                ['wget', '-q', url, '-O', str(local_path)],
                capture_output=True,
            )
            if result.returncode != 0:
                logger.warning(f'Failed to download {url}: {result.stderr.decode()}')
                return None
            return local_path

        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            futures = {
                executor.submit(_fetch_one, url, lastmod): (url, lastmod)
                for url, lastmod in self.urls_pending.items()
            }
            for future in as_completed(futures):
                url, lastmod = futures[future]
                try:
                    pdf_path = future.result()
                    if pdf_path is not None:
                        self.pdfs_pendings.append((pdf_path, lastmod))
                except Exception as exc:
                    logger.warning(f'Error fetching {url}: {exc}')

    def _filter_blacklist(self):
        urls_pending = {}
        blacklisted = 0

        for url in self.urls_pending:
            if path.basename(url) in blacklist:
                blacklisted += 1
                continue
            urls_pending[url] = self.urls_pending[url]

        self.urls_pending = urls_pending
        logger.info(f'blacklist filter: {blacklisted} ignored')

    def _filter_single(self):
        urls_pending = {}
        skipped = 0

        if len(allowlist) == 0:
            return

        for url in self.urls_pending:
            if path.basename(url) not in allowlist:
                skipped += 1
                continue
            urls_pending[url] = self.urls_pending[url]

        self.urls_pending = urls_pending
        logger.info(f'allowlist filter: {skipped} ignored')

    @staticmethod
    def _silence_third_party():
        """Kill noisy third-party loggers that install their own handlers."""
        for name in logging.Logger.manager.loggerDict:
            lg = logging.getLogger(name)
            if name == __name__:
                continue
            lg.setLevel(logging.CRITICAL)
            # Also silence handlers they added directly (e.g. RapidOCR)
            for h in lg.handlers:
                h.setLevel(logging.CRITICAL)

    def _docling_pdfs(self):
        """Convert all pending PDFs to Markdown using docling."""
        from docling.datamodel.base_models import ConversionStatus

        self._silence_third_party()
        logger.info(f'docling: {len(self.pdfs_pendings)} pdfs in queue')

        # Suppress raw fd-level stderr (pypdfium2 finalizer traces, etc.)
        real_stderr = os.fdopen(os.dup(2), 'w', closefd=True)
        for h in logging.getLogger().handlers:
            if isinstance(h, logging.StreamHandler) and h.stream is sys.stderr:
                h.stream = real_stderr

        devnull_fd = os.open(os.devnull, os.O_WRONLY)
        saved_stderr_fd = os.dup(2)
        os.dup2(devnull_fd, 2)
        os.close(devnull_fd)
        saved_stderr = sys.stderr
        sys.stderr = open(os.devnull, 'w')

        def _convert_one(pdf_path: Path, lastmod: str):
            md_path = pdf_path.with_suffix('.md')
            logger.info(f'convert: {pdf_path}')

            for backend in _BACKENDS:
                logger.debug(f'  with backend {backend} for {pdf_path}')
                result = _make_converter(backend).convert(str(pdf_path))
                if result.status in (ConversionStatus.SUCCESS, ConversionStatus.PARTIAL_SUCCESS):
                    md = result.document.export_to_markdown(compact_tables=True)
                    md_path.write_text(f'<!-- lastmod {lastmod} -->\n{md}')
                    pdf_path.unlink()
                    return
                logger.debug(f'convert: {pdf_path} failed with backend {backend} (status={result.status})')

            logger.warning(f'convert: {pdf_path} failed with all backends')

        try:
            with ThreadPoolExecutor(max_workers=max_docling_workers) as executor:
                futures = {
                    executor.submit(_convert_one, pdf_path, lastmod): pdf_path
                    for pdf_path, lastmod in self.pdfs_pendings
                }
                for future in as_completed(futures):
                    pdf_path = futures[future]
                    try:
                        future.result()
                    except Exception as exc:
                        msg = str(exc).split('\n')[0][:200]
                        logger.warning(f'Failed to convert {pdf_path}: {msg}')
        finally:
            sys.stderr.close()
            sys.stderr = saved_stderr
            os.dup2(saved_stderr_fd, 2)
            os.close(saved_stderr_fd)
            for h in logging.getLogger().handlers:
                if isinstance(h, logging.StreamHandler) and h.stream is real_stderr:
                    h.stream = sys.stderr
            real_stderr.close()


_GENERIC_HEADINGS = {
    'features', 'applications', 'general description', 'description', 'typical application',
    'typical applications', 'functional block diagram', 'table of contents', 'revision history',
    'product highlights', 'benefits and features', 'key features', 'overview', 'pin configuration',
}
_DESCRIPTION = re.compile(r'^##\s+(general\s+)?description\b', re.I)
_PART = re.compile(r'\b[A-Z][A-Za-z]{0,6}\d{2,6}[A-Za-z0-9]*(?:-[0-9][A-Za-z0-9]*)?\b')
_NOT_PART = re.compile(
    r'^(JESD\d|SPI|USB\d|IEC\d|ISO\d|EN\d|UL\d|RoHS|JEDEC|TIA|PCIe|DDR\d|LPDDR|SO\d|MSOP\d|QFN\d|'
    r'LFCSP\d|SOT\d|TSSOP\d|DFN\d|BGA\d|PDIP\d|SOIC\d|TO\d|SC\d|CP\d|RU\d|RM\d|RN\d|RT\d|UJ\d|'
    r'FIG\d|Rev\d|Figure\d|Table\d)', re.I)


def _doc_title(lines):
    """First specific heading, else the first sentence of the description."""
    for line in lines[:200]:
        if line.startswith('## '):
            heading = line[3:].strip()
            if heading.lower().rstrip(':') not in _GENERIC_HEADINGS and len(heading) > 8:
                return heading
            break
    for i, line in enumerate(lines[:2000]):
        if _DESCRIPTION.match(line):
            para = next((l.strip() for l in lines[i + 1:i + 20]
                         if l.strip() and not l.startswith(('#', '<!--', '|'))), '')
            return re.split(r'(?<=[a-z0-9)])\.\s', para)[0][:160]
    return ''


def _doc_parts(stem, text):
    """Part numbers sharing digits with the file name, or frequent ones,
    without OCR fragments (T1529 of LT1529) and ordering codes."""
    digits = set(re.findall(r'\d{3,}', stem))
    counts = collections.Counter(re.sub(r'^The(?=[A-Z])', '', m) for m in _PART.findall(text)
                                 if not _NOT_PART.match(m) and not re.search(r'[a-z]{4}', m))
    found = [p for p, n in counts.most_common() if any(d in p for d in digits) or n >= 5]
    return [p for p in found
            if not any(q != p and (q.endswith(p) or p.startswith(q)) for q in found)][:6]


def write_index():
    """Write the index of the Markdown documents, for the search."""
    docs = []
    for md_path in sorted(Path('media').rglob('*.md')):
        text = md_path.read_text(errors='replace')
        lines = text.split('\n')
        lastmod = Sitemap2MD._parse_lastmod_comment(lines[0]) or ''
        title = re.sub(r'\s+', ' ', _doc_title(lines)).strip()
        docs.append([md_path.as_posix(), title, _doc_parts(md_path.stem, text),
                     len(lines), len(text.encode()), lastmod])
    columns = ['path', 'title', 'parts', 'lines', 'size', 'lastmod']
    rows = ',\n'.join(json.dumps(doc, separators=(',', ':'), ensure_ascii=False) for doc in docs)
    with open(index_file, 'w') as f:
        f.write(f'{{"columns":{json.dumps(columns, separators=(",", ":"))},"docs":[\n{rows}\n]}}\n')
    logger.info(f'index: {len(docs)} documents in {index_file}')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--browser', action='store_true', help='Download PDFs via browser/Selenium')
    parser.add_argument('--index', action='store_true', help=f'Only write {index_file}')
    args = parser.parse_args()
    set_logging()
    if args.index:
        write_index()
    else:
        Sitemap2MD(browser=args.browser).do()

main()
