"""Search searchindex.js and relate to objects.inv

Translated to python from
./adi_doctools/themes/harmonic/scripts/search.js
That is a fork from sphinx provided search.
"""

import json
import logging
import pickle
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from email.utils import parsedate_to_datetime
from html.parser import HTMLParser
from io import StringIO, TextIOWrapper
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urljoin, urlparse, urlsplit
from urllib.request import urlopen

import snowballstemmer
from packaging.version import Version
from sphinx import __version__ as __sphinx_version__
from sphinx.ext.intersphinx._load import _InvConfig

from ..lut import open_repos, remote_doc, source_hostname_raw
from .argument_parser import get_arguments_search
from .aux_html2md import convert_html_to_markdown
from .logging import BLUE, DIM, NC, RESET
from .search_utils import (
    STOPWORDS,
    SearchResultsCache,
    calculate_limit_from_terminal,
    fetch_batch,
    fetch_last_modified,
    get_terminal_size,
    make_clickable_link,
    strip_ansi,
)
from .string_search import (
    error_format_src_not_applicable,
    error_format_src_requires_index_1,
    error_format_src_requires_index_2,
)

if Version(__sphinx_version__) < Version('9.0.0'):
    from sphinx.ext.intersphinx._load import _fetch_inventory
else:
    from sphinx.ext.intersphinx._load import _fetch_inventory_data, _load_inventory

repos = open_repos()
repos.pop('analogdevicesinc.github.io', None)

logger = logging.getLogger(__name__)

CACHE_DIR = Path('/tmp/adoc.search')
_results_cache = SearchResultsCache(CACHE_DIR, 'last_results')

SCORE_TITLE = 15
SCORE_PARTIAL_TITLE = 8
SCORE_TERM = 5
SCORE_PARTIAL_TERM = 2


def split_strings_in_tuple(t):
    out = []
    for item in t:
        if isinstance(item, str):
            out.extend(item.split())
        else:
            out.append(item)
    return tuple(out)


def extract_path_from_url(url):
    """Extract a pathname from URL for display."""
    if '://' in url:
        path = url.split('://', 1)[1]
    else:
        path = url

    if '/' in path:
        parts = path.split('/', 1)
        if len(parts) > 1:
            path = parts[1]

    if '#' in path:
        path = path.split('#')[0]

    path = path.removesuffix('.html')

    return path



class HTMLTextExtractor(HTMLParser):
    """Extract text content from HTML, skipping scripts and styles."""

    def __init__(self):
        super().__init__()
        self.text = StringIO()
        self.skip = False

    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'):
            self.skip = True

    def handle_endtag(self, tag):
        if tag in ('script', 'style'):
            self.skip = False

    def handle_data(self, data):
        if not self.skip:
            self.text.write(data)

    def get_text(self):
        return self.text.getvalue()


def get_cache_path(url):
    """Get the cache file path for a given URL."""
    parsed = urlparse(url)

    parts = [parsed.netloc]

    path = parsed.path.strip('/')
    path = path[:-len("/searchindex.js")]
    parts.append(path.replace('/', '.'))

    filename = '.'.join(parts) + '.json'

    return CACHE_DIR / filename


def fetch_repo_data_batch(repo_sources, last_modified_map):
    """Fetch search indexes and inventories for all repos in parallel."""
    results = {}

    def fetch_repo(repo_name, repo_url):
        searchindex_last_modified = last_modified_map.get(repo_url)
        base_url = get_base_url(repo_url)
        inv_url = base_url + 'objects.inv'
        inv_last_modified = last_modified_map.get(inv_url)

        try:
            index_data = fetch_search_index(repo_url, searchindex_last_modified)
            if index_data is None:
                return repo_url, (None, None, base_url)

            inventory = fetch_intersphinx_inventory(base_url, inv_last_modified)
            return repo_url, (index_data, inventory, base_url)
        except (URLError, ValueError) as e:
            logger.warning(f"Failed to fetch {repo_name or repo_url}: {e}")
            return repo_url, (None, None, base_url)

    with ThreadPoolExecutor(max_workers=min(len(repo_sources), 20)) as executor:
        futures = [executor.submit(fetch_repo, name, url) for name, url in repo_sources]
        for future in futures:
            repo_url, data = future.result()
            results[repo_url] = data

    return results


def is_cache_valid(cache_path, remote_last_modified):
    """Check if cache file exists and is still valid based on Last-Modified header."""
    if not cache_path.exists() or not remote_last_modified:
        return False

    try:
        with open(cache_path, 'r', encoding='utf-8') as f:
            cached_data = json.load(f)
    except (json.JSONDecodeError, OSError) as e:
        logger.debug(f"Failed to load cache {cache_path}: {e}")
        return False

    if isinstance(cached_data, dict) and cached_data.get('__cache_error__'):
        return False

    cached_last_modified_str = cached_data.get('__cache_metadata__', {}).get('last_modified')
    if not cached_last_modified_str:
        return False

    cached_last_modified = parsedate_to_datetime(cached_last_modified_str)
    return remote_last_modified <= cached_last_modified


def load_from_cache(cache_path):
    """Load search index from cache file."""
    with open(cache_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    if isinstance(data, dict) and data.get('__cache_error__'):
        return None

    if isinstance(data, dict) and '__cache_metadata__' in data:
        data = {k: v for k, v in data.items() if k != '__cache_metadata__'}

    return data


def save_to_cache(cache_path, data, last_modified=None):
    """Save search index to cache file with Last-Modified metadata."""
    cache_path.parent.mkdir(parents=True, exist_ok=True)

    cache_data = dict(data) if isinstance(data, dict) else data

    if last_modified and isinstance(cache_data, dict):
        cache_data['__cache_metadata__'] = {
            'last_modified': last_modified.strftime('%a, %d %b %Y %H:%M:%S GMT') if hasattr(last_modified, 'strftime') else str(last_modified)
        }

    with open(cache_path, 'w', encoding='utf-8') as f:
        json.dump(cache_data, f)


def save_error_to_cache(cache_path, error_type, url):
    """Save an error marker to cache file."""
    cache_path.parent.mkdir(parents=True, exist_ok=True)

    error_marker = {
        '__cache_error__': True,
        'error_type': error_type,
        'url': url,
        'timestamp': time.time()
    }

    with open(cache_path, 'w', encoding='utf-8') as f:
        json.dump(error_marker, f)


def save_search_results(results):
    """Save search results to temp file for --fetch option."""
    results_data = []
    for i, (title, url, score, repo_name, doc_ref, label_refs, docname) in enumerate(results):
        results_data.append({
            'index': i,
            'title': title,
            'url': url,
            'score': score,
            'repo': repo_name,
            'docname': docname,
            'doc_ref': doc_ref
        })
    _results_cache.save(results_data)


def load_search_results():
    """Load previous search results from temp file."""
    return _results_cache.load()


def encode_url_path(url):
    parts = urlsplit(url)
    return parts._replace(path=quote(parts.path, safe="/%:@!$&'()*+,;=")).geturl()


def fetch_url_content(url, format='md', document=None):
    """Fetch a published document as Markdown or HTML."""
    if format == 'src':
        print(error_format_src_not_applicable)
        print(error_format_src_requires_index_1)
        print(error_format_src_requires_index_2)
        sys.exit(1)

    url = encode_url_path(url)
    document = document or url
    try:
        with urlopen(url, timeout=30) as response:
            html_content = response.read().decode('utf-8')
    except HTTPError as e:
        logger.error(f"HTTP {e.code} - {url}")
        sys.exit(1)
    except URLError as e:
        logger.error(f"Failed to fetch URL - {e.reason}")
        sys.exit(1)
    except UnicodeDecodeError as e:
        logger.error(f"{e}")
        sys.exit(1)

    if format == 'html':
        print_content('HTML', document, html_content)
    else:
        markdown = convert_html_to_markdown(url, html_content)
        if markdown is None:
            logger.error("Failed to convert HTML to Markdown")
            sys.exit(1)
        print_content('Markdown', document, markdown)


def fetch_source_file(index, format='src'):
    """Fetch a result from the previous cached search."""
    results = load_search_results()

    if results is None:
        logger.error("No previous search results found. Run a search first.")
        sys.exit(1)

    result = None
    for r in results:
        if r['index'] == index:
            result = r
            break

    if result is None:
        logger.error(f"No result found at index {index}. Valid indices: 0-{len(results) - 1}")
        sys.exit(1)

    repo_name = result['repo']
    docname = result['docname']
    document = f'{repo_name}/{docname}' if repo_name else None
    if format != 'src':
        fetch_url_content(result['url'], format=format, document=document)
        return

    if not repo_name or repo_name not in repos:
        logger.error(f"Unknown source location for '{repo_name or 'unknown'}'.")
        print("  " + ", ".join(sorted(repos.keys())))
        sys.exit(1)

    repo_info = repos[repo_name]
    pathname = repo_info['pathname']
    branch = repo_info['branch']

    # Construct the source file path
    # docname is like "library/axi_dmac/index" -> "library/axi_dmac/index.rst"
    # or could be other extensions
    source_extensions = ['.rst', '.md']

    source_url = None
    content = None

    for ext in source_extensions:
        # Build the full path: pathname/docname.ext
        if pathname:
            full_path = f"{pathname}/{docname}{ext}"
        else:
            full_path = f"{docname}{ext}"

        # Use source_hostname_raw template
        test_url = encode_url_path(source_hostname_raw.format(
            repository=repo_name,
            branch=branch,
            pathname=full_path
        ))

        try:
            response = urlopen(test_url)
            content = response.read().decode('utf-8')
            source_url = test_url
            break
        except HTTPError as e:
            logger.debug(str(e))

    if content is None:
        logger.error(f"Could not fetch source file. Tried extensions: {', '.join(source_extensions)}")
        print(f"URL: {result['url']}")
        sys.exit(1)

    include_pattern = re.compile(r'^\s*\.\.\s+include::\s+(.+?)\s*$', re.MULTILINE)
    lines = [line for line in content.strip().split('\n') if line.strip() and not line.strip().startswith('..') or line.strip().startswith('.. include::')]

    if len(lines) <= 1:
        match = include_pattern.search(content)
        if match:
            include_path = match.group(1).strip()

            # Resolve the include path relative to the current file
            # The current file path is like "doc/sphinx/source/drivers/adc/ad405x.rst"
            # The include path is like "../../../../../drivers/adc/ad405x/README.rst"

            if pathname:
                current_file_path = f"{pathname}/{docname}"
            else:
                current_file_path = docname

            current_dir = '/'.join(current_file_path.split('/')[:-1]) if '/' in current_file_path else ''

            if current_dir:
                resolved_path = f"{current_dir}/{include_path}"
            else:
                resolved_path = include_path

            path_parts = []
            for part in resolved_path.split('/'):
                if part == '..':
                    if path_parts:
                        path_parts.pop()
                elif part and part != '.':
                    path_parts.append(part)

            resolved_path = '/'.join(path_parts)

            included_url = encode_url_path(source_hostname_raw.format(
                repository=repo_name,
                branch=branch,
                pathname=resolved_path
            ))

            try:
                logger.debug(f"Following include directive to: {include_path}")
                response = urlopen(included_url)
                content = response.read().decode('utf-8')
                source_url = included_url
            except HTTPError as e:
                if e.code == 404:
                    logger.warning("Could not fetch included file (404). Showing original content.")
                    print(f"Attempted URL: {included_url}\n")
                else:
                    logger.warning(f"Could not fetch included file (HTTP {e.code}). Showing original content.")
            except (URLError, UnicodeDecodeError) as e:
                logger.warning(f"Could not fetch included file: {e}. Showing original content.")

    source_format = 'Markdown' if urlsplit(source_url).path.lower().endswith('.md') else 'reST'
    print_content(f'Source ({source_format})', document, content)


def print_content(format_label, document, content):
    terminal_width, _ = get_terminal_size()
    print(f'Format: {format_label}')
    print(f'Document: {document}')
    print()
    print('-' * terminal_width)
    print(content, end='' if content.endswith('\n') else '\n')


def get_inventory_cache_path(base_url):
    """Get cache path for objects.inv based on base URL."""
    inv_url = base_url.rstrip('/') + '/objects.inv'
    parsed = urlparse(inv_url)

    parts = [parsed.netloc]

    path = parsed.path.strip('/')
    path = path[:-len("/objects.inv")]
    parts.append(path.replace('/', '.'))

    filename = '.'.join(parts) + '.inv.pickle'
    return CACHE_DIR / filename


def get_inventory_metadata_path(cache_path):
    """Get metadata file path for inventory cache."""
    return cache_path.with_suffix('.meta.json')


def is_inventory_cache_valid(cache_path, remote_last_modified):
    """Check if inventory cache is valid based on Last-Modified header."""
    if not cache_path.exists():
        return False

    if not remote_last_modified:
        return False

    metadata_path = get_inventory_metadata_path(cache_path)
    if not metadata_path.exists():
        return False

    try:
        with open(metadata_path, 'r', encoding='utf-8') as f:
            metadata = json.load(f)
    except json.JSONDecodeError as e:
        logger.error(f"Failed to load inventory metadata {metadata_path}: {e}")
        return False

    if metadata.get('__cache_error__'):
        return False

    cached_last_modified_str = metadata.get('last_modified')
    if not cached_last_modified_str:
        return False

    cached_last_modified = parsedate_to_datetime(cached_last_modified_str)

    return remote_last_modified <= cached_last_modified


def load_inventory_from_cache(cache_path):
    """Load inventory from cache file."""
    metadata_path = get_inventory_metadata_path(cache_path)

    if metadata_path.exists():
        try:
            with open(metadata_path, 'r', encoding='utf-8') as f:
                metadata = json.load(f)
                if metadata.get('__cache_error__'):
                    return None
        except (json.JSONDecodeError, OSError):
            pass

    with open(cache_path, 'rb') as f:
        return pickle.load(f)


def save_inventory_to_cache(cache_path, inventory, last_modified=None):
    """Save inventory to cache file with Last-Modified metadata."""
    cache_path.parent.mkdir(parents=True, exist_ok=True)

    with open(cache_path, 'wb') as f:
        pickle.dump(inventory, f)

    metadata_path = get_inventory_metadata_path(cache_path)
    metadata = {}
    if last_modified:
        if hasattr(last_modified, 'strftime'):
            metadata['last_modified'] = last_modified.strftime('%a, %d %b %Y %H:%M:%S GMT')
        else:
            metadata['last_modified'] = str(last_modified)

    with open(metadata_path, 'w', encoding='utf-8') as f:
        json.dump(metadata, f)


def save_inventory_error_to_cache(cache_path, error_type, url):
    """Save an error marker for inventory cache."""
    cache_path.parent.mkdir(parents=True, exist_ok=True)

    metadata_path = get_inventory_metadata_path(cache_path)

    error_marker = {
        '__cache_error__': True,
        'error_type': error_type,
        'url': url,
        'timestamp': time.time()
    }

    with open(metadata_path, 'w', encoding='utf-8') as f:
        json.dump(error_marker, f)


def fetch_search_index(url, remote_last_modified=None):
    """Fetch and parse searchindex.js from URL, with Last-Modified based caching."""
    cache_path = get_cache_path(url)

    if is_cache_valid(cache_path, remote_last_modified):
        cached_data = load_from_cache(cache_path)
        if cached_data is not None:
            return cached_data

    try:
        with urlopen(url, timeout=30) as response:
            content = response.read().decode('utf-8')
            if remote_last_modified is None:
                last_modified_str = response.headers.get('Last-Modified')
                remote_last_modified = parsedate_to_datetime(last_modified_str) if last_modified_str else None
    except HTTPError as e:
        if e.code == 404:
            save_error_to_cache(cache_path, '404', url)
            return None
        raise URLError(f"HTTP {e.code}: {url}")
    except URLError as e:
        raise URLError(f"Failed to fetch {url}: {e.reason}")

    match = re.search(r'Search\.setIndex\((.*)\)', content, re.DOTALL)
    if not match:
        raise ValueError("Could not find Search.setIndex() in searchindex.js")

    json_str = match.group(1)
    try:
        data = json.loads(json_str)
        save_to_cache(cache_path, data, remote_last_modified)
        return data
    except json.JSONDecodeError as e:
        raise ValueError(f"Failed to parse searchindex.js JSON: {e}")


def fetch_intersphinx_inventory(base_url, remote_last_modified=None):
    """Fetch and parse intersphinx objects.inv file, with Last-Modified based caching."""
    if not base_url.endswith('/'):
        base_url += '/'

    inv_url = base_url + 'objects.inv'
    cache_path = get_inventory_cache_path(base_url)

    if is_inventory_cache_valid(cache_path, remote_last_modified):
        try:
            cached_inv = load_inventory_from_cache(cache_path)
            if cached_inv is not None:
                return cached_inv
        except (pickle.UnpicklingError, OSError, EOFError) as e:
            logger.debug(f"Failed to load inventory cache: {e}")

    config = _InvConfig(
        intersphinx_cache_limit=5,
        intersphinx_timeout=10,
        tls_verify=True,
        tls_cacerts=None,
        user_agent='',
    )

    try:
        if Version(__sphinx_version__) < Version('9.0.0'):
            inv = _fetch_inventory(
                target_uri='',
                inv_location=inv_url,
                config=config,
                srcdir=Path(),
            )
        else:
            raw_data, target_uri = _fetch_inventory_data(
                target_uri='',
                inv_location=inv_url,
                config=config,
                srcdir=Path(),
                cache_path=None,
            )
            inv = _load_inventory(raw_data, target_uri=target_uri)
        save_inventory_to_cache(cache_path, inv, remote_last_modified)
        return inv
    except HTTPError as e:
        if e.code == 404:
            save_inventory_error_to_cache(cache_path, '404', inv_url)
            return None
        raise
    except URLError as e:
        logger.debug(f"Failed to fetch inventory {inv_url}: {e.reason}")
        return None


def get_document_links(inventory, docname, repo_name, base_url):
    """Resolve the published document URL and its intersphinx references."""
    data = inventory.data if inventory else {}
    doc_item = data.get('std:doc', {}).get(docname)
    doc_uri = doc_item.uri if doc_item else f'{docname}.html'
    doc_ref = None
    if doc_item:
        role = f'external+{repo_name}' if repo_name else 'std'
        doc_ref = f":{role}:doc:`{docname}`"

    label_refs = []
    label_prefix = f'{doc_uri}#'
    for label_name, inv_item in data.get('std:label', {}).items():
        if inv_item.uri.startswith(label_prefix):
            full_url = encode_url_path(urljoin(base_url, inv_item.uri))
            role = f'external+{repo_name}:ref' if repo_name else 'std:label'
            label_refs.append((f":{role}:`{label_name}`", label_name, full_url))

    return encode_url_path(urljoin(base_url, doc_uri)), doc_ref, label_refs


def get_base_url(searchindex_url):
    """Extract base documentation URL from searchindex.js URL."""
    return searchindex_url.rsplit('/', 1)[0] + '/'


def stem_query(query_terms, stemmer):
    """Stem query terms and filter stopwords."""
    stemmed = []
    for term in query_terms:
        term_lower = term.lower()
        if term_lower not in STOPWORDS:
            stemmed.append(stemmer.stemWord(term_lower))
    return stemmed


def extract_html_text(html_content, anchor=None):
    """Extract text from HTML content."""
    try:
        # Try to find [role="main"] section
        main_match = re.search(r'<[^>]+role=["\']main["\'][^>]*>(.*)',
                              html_content, re.DOTALL | re.IGNORECASE)

        if main_match:
            content = main_match.group(1)
        else:
            content = html_content

        # If anchor specified, try to extract that section
        if anchor:
            anchor_id = anchor.lstrip('#')
            patterns = [
                rf'<[^>]+id=["\']?{re.escape(anchor_id)}["\']?[^>]*>(.*?)(?=<h[1-6][^>]*>|</section>|</div>|$)',
                rf'id=["\']?{re.escape(anchor_id)}["\']?[^>]*>([^<]*.*?)(?=<h[1-6]|</(?:div|section)|$)',
            ]

            for pattern in patterns:
                anchor_match = re.search(pattern, content, re.DOTALL | re.IGNORECASE)
                if anchor_match:
                    content = anchor_match.group(1)
                    break

        extractor = HTMLTextExtractor()
        extractor.feed(content)
        text = extractor.get_text()

        text = re.sub(r'\s+', ' ', text).strip()
        return text
    except (re.error, ValueError, TypeError, AttributeError):
        return ""


def get_summary(html_content, query_terms, anchor=None, max_chars=480):
    """Extract a summary from HTML content around the first matching keyword."""
    text = extract_html_text(html_content, anchor)
    if not text:
        return None

    text_lower = text.lower()

    positions = []
    for term in query_terms:
        term_lower = term.lower()
        pos = text_lower.find(term_lower)
        if pos >= 0:
            positions.append(pos)

    if not positions:
        start_pos = 0
    else:
        start_pos = max(min(positions) - 180, 0)

    summary = text[start_pos:start_pos + max_chars].strip()

    for term in query_terms:
        if term.lower() in STOPWORDS:
            continue
        pattern = re.compile(re.escape(term), re.IGNORECASE)
        summary = pattern.sub(lambda m: f'\033[93m{m.group()}\033[0m', summary)

    prefix = "..." if start_pos > 0 else ""
    suffix = "..." if start_pos + max_chars < len(text) else ""

    summary = prefix + summary + suffix

    return summary


def search_index(index_data, query_terms, stemmer):
    """Search the index for query terms."""
    results = {}

    docnames = index_data.get('docnames', [])
    titles = index_data.get('titles', [])
    alltitles = index_data.get('alltitles', {})
    titleterms = index_data.get('titleterms', {})
    terms = index_data.get('terms', {})

    # Stem query terms
    stemmed_terms = stem_query(query_terms, stemmer)
    if not stemmed_terms:
        return results

    query_lower = ' '.join(term.lower() for term in query_terms)

    # 1. Search in alltitles (exact and partial title matches)
    for title_text, occurrences in alltitles.items():
        title_lower = title_text.lower()

        # Check for exact match of full query
        if query_lower in title_lower:
            score = SCORE_TITLE
            if query_lower == title_lower:
                score = SCORE_TITLE + 5  # Bonus for exact match
            elif title_lower.startswith(query_lower):
                score = SCORE_TITLE + 2  # Bonus for prefix match
            else:
                score = SCORE_PARTIAL_TITLE

            for file_id, anchor in occurrences:
                if file_id < len(docnames):
                    docname = docnames[file_id]
                    key = (docname, anchor)
                    if key not in results or results[key][1] < score:
                        results[key] = (title_text, score)

        # Check for individual term matches in title
        else:
            matched_terms = sum(1 for term in query_terms if term.lower() in title_lower)
            if matched_terms > 0:
                # Score based on proportion of query terms found
                score = int(SCORE_PARTIAL_TITLE * (matched_terms / len(query_terms)))
                for file_id, anchor in occurrences:
                    if file_id < len(docnames):
                        docname = docnames[file_id]
                        key = (docname, anchor)
                        if key not in results or results[key][1] < score:
                            results[key] = (title_text, score)

    # 2. Search in titleterms (stemmed title keywords)
    for stemmed_term in stemmed_terms:
        if stemmed_term in titleterms:
            file_ids = titleterms[stemmed_term]
            if isinstance(file_ids, list):
                for file_id in file_ids:
                    if file_id < len(titles) and file_id < len(docnames):
                        title = titles[file_id]
                        docname = docnames[file_id]
                        key = (docname, None)
                        score = SCORE_PARTIAL_TITLE
                        if key not in results or results[key][1] < score:
                            results[key] = (title, score)

    # 3. Search in terms (full-text stemmed keywords)
    for stemmed_term in stemmed_terms:
        if stemmed_term in terms:
            file_ids = terms[stemmed_term]
            if isinstance(file_ids, list):
                for file_id in file_ids:
                    if file_id < len(titles) and file_id < len(docnames):
                        title = titles[file_id]
                        docname = docnames[file_id]
                        key = (docname, None)
                        # Only add if not already found with higher score
                        score = SCORE_TERM
                        if key not in results or results[key][1] < score:
                            results[key] = (title, score)

    return results


def format_results_sync(results, base_url, limit):
    """Format and sort search results (without summaries)."""
    formatted = []

    for (docname, anchor), (title, score) in results.items():
        url = urljoin(base_url, f"{docname}.html")
        if anchor:
            url += f"#{anchor}"

        formatted.append((title, url, score))

    formatted.sort(key=lambda x: (-x[2], x[0].lower()))

    return formatted[:limit]


def fetch_single_summary(url, query_terms):
    anchor = urlparse(url).fragment
    try:
        with urlopen(url, timeout=10) as response:
            html_content = response.read().decode('utf-8')
            return get_summary(html_content, query_terms, anchor)
    except (OSError, UnicodeDecodeError):
        return None


def display_search_results(results, query, verbose, show_repo):
    tty = sys.stdout.isatty()
    with ThreadPoolExecutor(max_workers=10) as executor:
        summaries = [executor.submit(fetch_single_summary, result[1], query) for result in results]
        for i, (title, url, score, repo_name, doc_ref, label_refs, _) in enumerate(results):
            if i:
                print()

            if show_repo and repo_name:
                title = f'[{repo_name}] {title}'
            if verbose:
                title = f'[Score: {score}] {title}'
            if tty:
                title = f'{BLUE}{title}{RESET}'
            print(f'[{i}] {title}')
            print(url)

            refs = [make_clickable_link(full_url, ref_text) for ref_text, _, full_url in label_refs]
            if doc_ref:
                refs.append(make_clickable_link(url, doc_ref))
            if refs:
                refs_line = ' '.join(refs)
                print(f'{DIM}{refs_line}{NC}' if tty else refs_line)

            summary = summaries[i].result()
            if summary:
                print(f'  {summary if tty else strip_ansi(summary)}')


def search():
    """Search Sphinx documentation.

    Fetches the search index from a Sphinx-generated documentation site
    and searches for the given query terms. Uses the same search algorithm
    as Sphinx's JavaScript search.

    If neither --url nor --repo is specified, searches all known repositories.

    Examples:

        # Search
        adoc search ad9084 profile
        adoc search --repo system-level -- user guide
        adoc search --repo system-level,hdl,no-OS -- axi
        adoc search --url https://analogdevicesinc.github.io/hdl/2023_R2 -- ad4630
        adoc search --repo hdl --limit 10 -- axi

        # Fetch by index from the previous search
        adoc search ad9084 --fetch 1
        adoc search --fetch 3                     # Default: converted markdown
        adoc search --fetch 3 --format src        # Source file (.rst or .md)
        adoc search --fetch 3 --format html       # html

        # Fetch by url
        adoc search --fetch https://analogdevicesinc.github.io/.../index.html

    Format options:
        html: Page html
        src:  Source file (.rst or .md)
        md:   Page html converted to Markdown (default)
    """
    args = get_arguments_search()

    if isinstance(sys.stdout, TextIOWrapper) and sys.stdout.errors == 'strict':
        sys.stdout.reconfigure(errors='backslashreplace')

    if args.fetch is not None:
        if args.fetch.startswith(('http://', 'https://')):
            fetch_url_content(args.fetch, format=args.format)
            return
        try:
            fetch_index = int(args.fetch)
        except ValueError:
            logger.error("--fetch must be either an integer index or a full URL")
            print(f"Got: {args.fetch}")
            sys.exit(1)
        fetch_source_file(fetch_index, format=args.format)
        return

    if not args.query:
        logger.error("Query is required")
        sys.exit(1)

    if args.url and args.repo:
        logger.error("Cannot specify both --url and --repo")
        sys.exit(1)

    url = args.url
    repo = args.repo
    if url and not url.endswith('searchindex.js'):
        if not url.endswith('/'):
            url += '/'
        url += 'searchindex.js'

    if not url and not repo:
        repo = 'all'

    limit = args.limit
    if limit is None:
        limit = calculate_limit_from_terminal()

    repo_sources = []  # List of (repo_name, url) tuples
    if repo:
        if repo.strip() == 'all':
            repo_names = sorted(repos.keys())
        else:
            repo_names = [r.strip() for r in repo.split(',')]

            unknown_repos = [r for r in repo_names if r not in repos]
            if unknown_repos:
                logger.error(f"Unknown repository(ies): {' '.join(unknown_repos)}")
                print(f"Available repositories: {' '.join(sorted(repos.keys()))}")
                sys.exit(1)

        for repo_name in repo_names:
            repo_url = f"{remote_doc}{repo_name}/searchindex.js"
            repo_sources.append((repo_name, repo_url))
    else:
        repo_sources = [(None, url)]

    # At this time, don't allow multiword exact match.
    query = split_strings_in_tuple(tuple(args.query))
    query_str = ' '.join(query)

    stemmer = snowballstemmer.stemmer('porter')

    try:
        all_results = []

        urls_to_check = []
        for repo_name, repo_url in repo_sources:
            urls_to_check.append(repo_url)  # searchindex.js URL
            base_url = get_base_url(repo_url)
            urls_to_check.append(base_url + 'objects.inv')  # objects.inv URL

        last_modified_map = fetch_batch(urls_to_check, fetch_last_modified)

        repo_data_map = fetch_repo_data_batch(repo_sources, last_modified_map)

        for repo_name, repo_url in repo_sources:
            data = repo_data_map.get(repo_url)
            if data is None:
                continue

            index_data, inventory, base_url = data
            if index_data is None:
                continue

            results = search_index(index_data, query, stemmer)

            for (docname, anchor), (title, score) in results.items():
                result_url, doc_ref, label_refs = get_document_links(inventory, docname, repo_name, base_url)
                if anchor:
                    result_url += f"#{anchor}"

                all_results.append({
                    'repo': repo_name,
                    'title': title,
                    'url': result_url,
                    'score': score,
                    'anchor': anchor,
                    'docname': docname,
                    'doc_ref': doc_ref,
                    'label_refs': label_refs
                })

        all_results.sort(key=lambda x: (-x['score'], x['title'].lower()))
        formatted_results = [(r['title'], r['url'], r['score'], r['repo'], r['doc_ref'], r['label_refs'], r['docname']) for r in all_results[:limit]]
        save_search_results(formatted_results)

        if not all_results:
            print(f'No results found for "{query_str}"')
            return

        display_search_results(formatted_results, query, args.verbose, show_repo=len(repo_sources) > 1)
        logger.debug("Fetch source with: adoc search --fetch <index>")

    except URLError as e:
        logger.error(str(e))
        sys.exit(1)
    except ValueError as e:
        logger.error(str(e))
        sys.exit(1)
    except Exception as e:  # noqa: BLE001
        logger.error(str(e))
        sys.exit(1)
