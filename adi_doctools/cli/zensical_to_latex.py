"""Convert built Zensical or MkDocs pages into a portable LaTeX build."""

from __future__ import annotations

import logging
import math
import os
import re
import shutil
import struct
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

import yaml
from lxml import etree, html

from ..theme.latex import latex_elements
from .aux_cover import generate_latex_cover

logger = logging.getLogger(__name__)
THEME = Path(__file__).resolve().parents[1] / 'theme' / 'pandoc'
CONFIG_NAMES = ('zensical.toml', 'mkdocs.yml', 'mkdocs.yaml')
MAKEFILE = '''.PHONY: all
all:
\tlatexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error document.tex
'''


class ConfigLoader(yaml.SafeLoader):
    pass


def _env_tag(loader, node):
    if isinstance(node, yaml.SequenceNode):
        names = loader.construct_sequence(node)
    else:
        names = [loader.construct_scalar(node)]
    default = names.pop() if len(names) > 1 else None
    return next((os.environ[name] for name in names if name in os.environ), default)


def _python_name(loader, name, node):
    return name


ConfigLoader.add_constructor('!ENV', _env_tag)
ConfigLoader.add_multi_constructor('tag:yaml.org,2002:python/name:', _python_name)


def read_config(config_file):
    if config_file.suffix == '.toml':
        if sys.version_info >= (3, 11):
            import tomllib
        else:
            import tomli as tomllib
        with config_file.open('rb') as f:
            return tomllib.load(f).get('project', {})
    return yaml.load(config_file.read_text(encoding='utf-8'), Loader=ConfigLoader) or {}


@dataclass
class Entry:
    level: int
    title: str | None
    path: str | None


def walk_nav(items, level=1):
    for item in items:
        if isinstance(item, str):
            yield Entry(level, None, item)
            continue
        (title, value), = item.items()
        if isinstance(value, str):
            yield Entry(level, title, value)
            continue
        first = urlsplit(value[0]) if value and isinstance(value[0], str) else None
        index = None
        if first and not (first.scheme or first.netloc) and Path(first.path).name == 'index.md':
            index, *value = value
        yield Entry(level, title, index)
        yield from walk_nav(value, level + 1)


def page_url(md_path, directory_urls):
    stem = md_path.removesuffix('.md')
    if not directory_urls:
        return stem + '.html'
    if stem == 'index' or stem.endswith('/index'):
        return stem[:-5]
    return stem + '/'


def page_key(path, directory_urls):
    path = unquote(path).lstrip('/')
    if not directory_urls:
        return path or 'index.html'
    if path == 'index.html' or path.endswith('/index.html'):
        path = path[:-len('index.html')]
    return path.rstrip('/')


def slug(text):
    return re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-') or 'home'


REMOVE_CLASSES = {
    'headerlink', 'md-content__button', 'md-source-file', 'md-feedback',
    'twemoji', 'emojione', 'md-clipboard', 'md-annotation__index',
}
REMOVE_TAGS = {'nav', 'script', 'style', 'button', 'input', 'form', 'svg'}


def classes(element):
    return (element.get('class') or '').split() if element is not None else []


def replace(old, new):
    new.tail = old.tail
    old.getparent().replace(old, new)


# Text width in inches: letter paper with the 1in margins passed to Pandoc
TEXT_WIDTH_IN = 6.5
# Image pixels per inch, as \sphinxpxdimen=.5bp in the Sphinx PDFs
IMAGE_DPI = 144


def fonts_tex():
    """The Sphinx font setup. Pandoc's template resets the main font's scale
    to 1, so ask for Scale=MatchLowercase again, or Inter (and everything
    matched to it) comes out about 27% larger than in the Sphinx PDFs."""
    return latex_elements['fontpkg'].replace(
        '\\setmainfont{Inter}', '\\setmainfont{Inter}[Scale=MatchLowercase]')


def pixel_size(data):
    """(width, height) in pixels from the header of a PNG, GIF, JPEG or WebP
    file, or None if unrecognized."""
    if data.startswith(b'\x89PNG\r\n\x1a\n') and data[12:16] == b'IHDR':
        return struct.unpack('>II', data[16:24])
    if data[:6] in (b'GIF87a', b'GIF89a'):
        return struct.unpack('<HH', data[6:10])
    if data[:4] == b'RIFF' and data[8:12] == b'WEBP':
        kind = data[12:16]
        if kind == b'VP8X':
            return (int.from_bytes(data[24:27], 'little') + 1,
                    int.from_bytes(data[27:30], 'little') + 1)
        if kind == b'VP8L' and data[20] == 0x2f:
            bits = int.from_bytes(data[21:25], 'little')
            return (bits & 0x3fff) + 1, ((bits >> 14) & 0x3fff) + 1
        if kind == b'VP8 ' and data[23:26] == b'\x9d\x01\x2a':
            w, h = struct.unpack('<HH', data[26:30])
            return w & 0x3fff, h & 0x3fff
        return None
    if data.startswith(b'\xff\xd8'):
        i = 2
        while i + 9 < len(data):
            if data[i] != 0xff:
                i += 1
                continue
            marker = data[i + 1]
            if marker == 0xff:
                i += 1
            elif marker == 0x01 or 0xd0 <= marker <= 0xd9:
                i += 2
            elif marker in (0xc4, 0xc8, 0xcc) or not 0xc0 <= marker <= 0xcf:
                i += 2 + struct.unpack('>H', data[i + 2:i + 4])[0]
            else:
                h, w = struct.unpack('>HH', data[i + 5:i + 9])
                return w, h
    return None


def copy_image(source, output, name):
    """Copy an image to output/assets/<name>, converting SVG to PDF. Returns
    the asset path relative to output, or None if it can't be included."""
    is_svg = source.suffix.lower() == '.svg'
    asset = f'assets/{name}{".pdf" if is_svg else source.suffix.lower()}'
    target = output / asset
    if not is_svg:
        shutil.copyfile(source, target)
    elif shutil.which('rsvg-convert'):
        subprocess.run(['rsvg-convert', '-f', 'pdf', '-o', str(target), str(source)], check=True)
    else:
        try:
            from ..tool.svg import svg_to_pdf
            svg_to_pdf(source, target)
        except ImportError:
            logger.warning('Install rsvg-convert or adi-doctools[pdf] to include SVG images: %s', source.name)
            return None
    return asset


def tex_escape(text):
    """Escape text for use in LaTeX."""
    special = {'\\': r'\textbackslash{}', '&': r'\&', '%': r'\%', '$': r'\$',
               '#': r'\#', '_': r'\_', '{': r'\{', '}': r'\}',
               '~': r'\textasciitilde{}', '^': r'\textasciicircum{}'}
    return ''.join(special.get(char, char) for char in text)


def copyright_tex(config):
    """The site's copyright, which can contain HTML such as &copy;, as plain
    text for the page footer."""
    text = config.get('copyright') or ''
    if text:
        text = ' '.join(html.fragment_fromstring(text, create_parent='div').text_content().split())
    return '\\makeatletter\n\\def\\adi@copyright{' + tex_escape(text) + '}\n\\makeatother\n'


def cover_logo(config, site_dir, output):
    """Copy extra.pdf_logo, a path in the built site, for the cover."""
    logo = (config.get('extra') or {}).get('pdf_logo')
    if not logo:
        return ''
    source = (site_dir / logo.lstrip('/')).resolve()
    if not source.is_relative_to(site_dir) or not source.is_file():
        logger.warning('pdf_logo not found in the built site: %s', logo)
        return ''
    (output / 'assets').mkdir(exist_ok=True)
    return copy_image(source, output, 'cover-logo') or ''


def image_size(source):
    """(share of the text width, height in inches) for a raster image, from
    its pixel size at IMAGE_DPI and up to 90% of the text width, or None.
    DPI metadata in screenshots is unreliable, so it's ignored."""
    if source.suffix.lower() not in ('.png', '.jpg', '.jpeg', '.gif', '.webp'):
        return None
    try:
        with open(source, 'rb') as f:
            size = pixel_size(f.read(1 << 16))
    except (OSError, struct.error, IndexError):
        return None
    if not size or not size[0] or not size[1]:
        return None
    px_w, px_h = size
    share = min(px_w / IMAGE_DPI / TEXT_WIDTH_IN, 0.9)
    return share, share * TEXT_WIDTH_IN * px_h / px_w


class PageConverter:
    def __init__(self, site_dir, url_ids, output, site_url, directory_urls):
        self.site_dir = site_dir
        self.url_ids = url_ids
        self.output = output
        self.site_url = site_url
        self.directory_urls = directory_urls
        self.images = {}
        (output / 'assets').mkdir(exist_ok=True)

    def convert(self, article, url, page_id, level):
        for el in reversed(list(article.iterdescendants())):
            if el.tag in REMOVE_TAGS or not REMOVE_CLASSES.isdisjoint(classes(el)):
                el.drop_tree()

        h1 = article.find('.//h1')
        if h1 is not None:
            if anchor := h1.get('id'):
                replace(h1, html.Element('span', id=anchor))
            else:
                h1.drop_tree()

        self._code_blocks(article)
        self._admonitions(article)
        self._tabs(article)
        self._images(article, url)
        self._ids_and_links(article, url, page_id)
        self._headings(article, level)
        self._tables(article)

    def _code_blocks(self, root):
        for div in root.find_class('highlight'):
            if div.tag != 'div':
                continue
            lang = next((cls.removeprefix('language-') for cls in classes(div) + classes(div.find('.//code'))
                         if cls.startswith('language-')), '')
            pre = div.xpath('.//td[contains(concat(" ", normalize-space(@class), " "), " code ")]//pre')
            pre = pre[0] if pre else div.find('.//pre')
            if pre is None:
                continue
            block = html.Element('pre')
            code = etree.SubElement(block, 'code')
            if lang and lang not in ('text', 'plaintext'):
                block.set('class', lang)
                code.set('class', lang)
            code.text = pre.text_content().rstrip('\n')
            replace(div, block)

    def _admonitions(self, root):
        for el in root.iterdescendants('div', 'details'):
            kinds = classes(el)
            if el.tag == 'div' and 'admonition' not in kinds:
                continue
            kinds = [c for c in kinds if c not in ('admonition', 'inline', 'end')]
            title = next((child for child in el if child.tag == 'summary'
                          or (child.tag == 'p' and 'admonition-title' in classes(child))), None)
            if title is None:
                text = kinds[0].title() if kinds else 'Note'
            else:
                text = ' '.join(title.text_content().split())
                title.drop_tree()
            el.tag = 'div'
            el.set('class', ' '.join(['admonition', *kinds]))
            el.set('data-title', text)

    def _tabs(self, root):
        for tabs in reversed(root.find_class('tabbed-set')):
            labels = [label for el in tabs if 'tabbed-labels' in classes(el) for label in el.findall('label')]
            labels = labels or tabs.findall('label')
            groups = [el for el in tabs if 'tabbed-content' in classes(el)]
            blocks = [el for group in groups for el in group if 'tabbed-block' in classes(el)] or groups
            if not labels or len(labels) != len(blocks):
                continue
            out = html.Element('div', attrib={'class': 'tabs'})
            for label, block in zip(labels, blocks):
                p = etree.SubElement(out, 'p')
                etree.SubElement(p, 'strong').text = label.text_content().strip()
                p.tail = block.text
                out.extend(block)
            replace(tabs, out)

    def _images(self, root, page):
        for link in root.find_class('glightbox'):
            if link.tag == 'a':
                link.drop_tag()
        for img in list(root.iterdescendants('img')):
            parts = urlsplit(urljoin('/' + page, img.get('src', '')))
            if parts.scheme or parts.netloc or parts.fragment == 'only-dark':
                img.drop_tree()
                continue
            source = (self.site_dir / unquote(parts.path).lstrip('/')).resolve()
            if not source.is_relative_to(self.site_dir) or not source.is_file():
                logger.warning('%s: image not found: %s', page, img.get('src', ''))
                img.drop_tree()
                continue
            if source not in self.images:
                self.images[source] = self._copy_image(source)
            asset = self.images[source]
            if asset is None:
                img.drop_tree()
                continue
            img.set('src', asset)
            for attr in ('width', 'height', 'style', 'loading'):
                img.attrib.pop(attr, None)
            size = image_size(source)
            if size:
                share, height_in = size
                img.set('width', f'{max(share * 100, 1):.0f}%')
                # Read by latex.lua to keep a step's text with its image
                img.set('data-height-in', f'{height_in:.2f}')

    def _copy_image(self, source):
        return copy_image(source, self.output, f'image-{len(self.images) + 1}')

    def _ids_and_links(self, root, page, page_id):
        for el in root.xpath('.//*[@id]'):
            el.set('id', f'{page_id}--{el.get("id")}')
        for link in root.iterdescendants('a'):
            href = link.get('href')
            if href is None:
                continue
            parts = urlsplit(href)
            if parts.scheme or parts.netloc:
                continue
            if href.startswith('#'):
                target = page_id
            else:
                parts = urlsplit(urljoin('/' + page, href))
                target = self.url_ids.get(page_key(parts.path, self.directory_urls))
            if target:
                fragment = f'--{unquote(parts.fragment)}' if parts.fragment else ''
                link.set('href', f'#{target}{fragment}')
            elif self.site_url:
                link.set('href', urljoin(self.site_url.rstrip('/') + '/', parts.geturl().lstrip('/')))
            else:
                link.drop_tag()

    def _headings(self, root, level):
        for heading in root.iterdescendants('h2', 'h3', 'h4', 'h5', 'h6'):
            depth = level + int(heading.tag[1]) - 1
            if depth <= 6:
                heading.tag = f'h{depth}'
            else:
                # Pandoc keeps the div's ID in LaTeX but drops IDs on paragraphs.
                heading.tag = 'div'
                strong = html.Element('strong')
                strong.text, heading.text = heading.text, None
                strong.extend(list(heading))
                etree.SubElement(heading, 'p').append(strong)

    def _tables(self, root):
        for table in root.iterdescendants('table'):
            rows = [row.xpath('./td | ./th') for row in table.xpath('./tr | ./*/tr')]
            ncols = max(map(len, rows), default=0)
            if ncols < 2:
                continue
            weights = [1.0] * ncols
            for row in rows:
                for i, cell in enumerate(row):
                    weights[i] = max(weights[i], math.sqrt(len(cell.text_content().strip()) + 1))
            for group in table.findall('colgroup'):
                table.remove(group)
            group = html.Element('colgroup')
            total = sum(weights)
            for weight in weights:
                etree.SubElement(group, 'col', style=f'width: {100 * weight / total:.1f}%')
            table.insert(0, group)


def combine_pages(config, site_dir, output):
    directory_urls = config.get('use_directory_urls', True)
    used_ids = set()
    urls = {}
    pages = []
    for entry in walk_nav(config['nav']):
        if entry.path:
            parts = urlsplit(entry.path)
            if parts.scheme or parts.netloc:
                continue
            url = page_url(unquote(parts.path), directory_urls)
            relative = url + 'index.html' if not url or url.endswith('/') else url
            file = (site_dir / relative.lstrip('/')).resolve()
            if not file.is_relative_to(site_dir) or not file.is_file():
                logger.warning('%s: built page not found (%s)', entry.path, file)
                continue
        else:
            url, file = None, None
        base = 'p-' + slug(entry.path.removesuffix('.md')) if entry.path else 's-' + slug(entry.title or 'section')
        page_id, i = base, 1
        while page_id in used_ids:
            i += 1
            page_id = f'{base}-{i}'
        used_ids.add(page_id)
        if url is not None:
            urls.setdefault(page_key(url, directory_urls), page_id)
        pages.append((entry, url, file, page_id))

    if not urls:
        raise ValueError(f'no pages from nav found in {site_dir}')

    converter = PageConverter(site_dir, urls, output, config.get('site_url'), directory_urls)
    combined = html.document_fromstring('<html><head><meta charset="utf-8"></head><body></body></html>')
    body = combined.find('body')
    for entry, url, file, page_id in pages:
        level = min(entry.level, 6)
        article = None
        if file:
            document = html.document_fromstring(file.read_text(encoding='utf-8'))
            article = next((el for el in document.find_class('md-content__inner') if el.tag == 'article'), None)
            if article is None:
                article = document.find('.//article')
            if article is None:
                article = next(iter(document.find_class('md-content')), None)
            if article is None:
                logger.warning('%s: no article element, page skipped', url)
                continue
        title = entry.title
        if not title and article is not None:
            h1 = article.find('.//h1')
            title = ' '.join(h1.text_content().strip().rstrip('¶').split()) if h1 is not None else entry.path
        heading = etree.SubElement(body, f'h{level}', id=page_id)
        heading.text = title or ''
        if article is not None:
            converter.convert(article, url, page_id, level)
            heading.tail = article.text
            body.extend(article)
    (output / 'combined.html').write_bytes(html.tostring(combined, encoding='utf-8'))


def zensical_to_latex(args):
    try:
        config_file = args.config or next((p for p in map(Path, CONFIG_NAMES) if p.is_file()), None)
        if config_file is None:
            raise ValueError('no zensical.toml or mkdocs.yml found; pass --config')
        config_file = config_file.resolve()
        config = read_config(config_file)
        if not isinstance(config, dict) or not config.get('nav'):
            raise ValueError(f'{config_file} must define nav to determine the PDF page order')
        site_dir = (config_file.parent / (config.get('site_dir') or 'site')).resolve()
        if not site_dir.is_dir():
            raise ValueError(f'no built site at {site_dir}; build it first')
        pandoc = shutil.which('pandoc')
        if pandoc is None:
            raise ValueError('Pandoc is required; install Pandoc 3.x and try again')

        title = config.get('site_name') or 'Documentation'
        description = config.get('site_description') or ''
        author = config.get('site_author') or 'Analog Devices, Inc.'
        output = Path('_build/latex').resolve()
        if output.is_relative_to(site_dir):
            raise ValueError('the output directory must be outside the built site')
        output.mkdir(parents=True, exist_ok=True)
        combine_pages(config, site_dir, output)
        (output / 'fonts.tex').write_text(fonts_tex(), encoding='utf-8')
        (output / 'copyright.tex').write_text(copyright_tex(config), encoding='utf-8')
        logo = cover_logo(config, site_dir, output)
        cover = generate_latex_cover(str(output), title, description, author, args.version, logo=logo)
        (output / 'cover.tex').write_text(cover + '\\pagenumbering{roman}\n', encoding='utf-8')
        subprocess.run([
            pandoc, 'combined.html', '-f', 'html', '-t', 'latex', '-s', '-o', 'document.tex',
            '--top-level-division=part', '--number-sections', '--toc', '--toc-depth=2',
            '--lua-filter', str(THEME / 'latex.lua'),
            '--include-in-header', 'fonts.tex',
            '--include-in-header', 'copyright.tex',
            '--include-in-header', str(THEME / 'preamble.tex'),
            '--include-before-body', 'cover.tex',
            '-V', 'documentclass=report', '-V', 'classoption=oneside',
            '-V', 'papersize=letter', '-V', 'fontsize=10pt', '-V', 'geometry:margin=1in',
            '-M', f'title-meta={title}', '-M', f'author-meta={author}', '-V', 'lang=en-US', '-V', 'secnumdepth=2',
            '-V', 'colorlinks=true', '-V', 'linkcolor=linkcolor', '-V', 'urlcolor=urlcolor',
            '-V', 'citecolor=citecolor', '-V', 'toccolor=linkcolor',
        ], cwd=output, check=True)
        (output / 'Makefile').write_text(MAKEFILE, encoding='utf-8')
    except (OSError, ValueError, yaml.YAMLError, etree.LxmlError, subprocess.CalledProcessError) as exc:
        logger.error('%s', exc)
        return 1

    logger.info('LaTeX written to %s; run make there to build document.pdf.', output)
    return 0
