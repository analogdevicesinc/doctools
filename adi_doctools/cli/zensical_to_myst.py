"""Convert MkDocs/Zensical Markdown sources to Sphinx and MyST in place."""

import logging
import os
import re
from pathlib import Path

from .zensical_to_latex import CONFIG_NAMES, read_config, walk_nav

logger = logging.getLogger(__name__)

BLOCK = re.compile(r'^( *)(!!!|\?\?\?\+?|===\+?)\s*([\w-]+)?(?:\s*["\']([^"\']*)["\'])?\s*$')
FENCE = re.compile(r'^\s*(`{3,}|~{3,})\s*([\w+-]*)')
HEADING_ID = re.compile(r'^(\s*#{1,6}\s+.*?)\s*\{#([^}\s]+)[^}]*\}\s*$')
ANCHOR = re.compile(r'<a\s+(?:name|id)="([^"]+)"\s*>\s*</a>|\[\]\{#([^}\s]+)[^}]*\}')
SPAN_ATTRS = re.compile(r'(\[\]\{#[^}\s]+)\s[^}]*\}')
MKDOCSTRINGS = re.compile(r'^( *):::\s+(\S+)\s*$')
ICON = re.compile(r':(?:octicons|material|fontawesome|simple)-[\w-]+: ?')
ATTR = re.compile(r'(?<=\))\{:[^}]*\}')
THEME_IMAGE = re.compile(r'(!\[[^\]]*\]\([^)\s#]+)#only-(light|dark)((?:\s+"[^"]*")?)\)')
ID_LINK = re.compile(r'\]\((?!\w+:)[^)#\s]+\.md#([^)\s]+)\)')
SNIPPET = re.compile(r'^( *)--8<--\s+["\']([^"\']+)["\']\s*$')
ABBR = re.compile(r'^\*\[(.+?)\]:\s*(.+?)\s*$', re.MULTILINE)
GLOSSARY_TERM = re.compile(r'^(\S.*)\n {4}\S', re.MULTILINE)
PROTECTED = re.compile(r'(`[^`]*`|!?\[[^\]]*\]\([^)]*\)|<!--.*?-->|<[^>\n]*>|https?://\S+)')
MKDOCS_DEPENDENCY = re.compile(r'^\s*"?(mkdocs[\w.-]*|mike|adi-mkdocs[\w.-]*)["\s=<>~^!;\[,]', re.IGNORECASE)
SPHINX_DEPENDENCIES = ('adi-doctools', 'myst-parser')
ADMONITIONS = {'note', 'attention', 'caution', 'danger', 'error', 'hint', 'important', 'tip', 'warning'}
LANGUAGES = {'cmd': 'bat', 'gdb': 'text'}
GLOSSARY = 'glossary.md'


def option(items, name):
    """Return the settings of an extension or plugin, or None when it is not enabled."""
    if isinstance(items, dict):
        head, _, tail = name.partition('.')
        value = items.get(name, items.get(head, {}).get(tail) if tail else None)
        return None if value is None else value or {}
    for item in items or []:
        if item == name:
            return {}
        if isinstance(item, dict) and name in item:
            return item[name] or {}
    return None


def split_targets(line):
    """Return the ids of a heading or of an anchor-only line, and the line without them."""
    ids = [a or b for a, b in ANCHOR.findall(line)]
    rest = ANCHOR.sub('', line).rstrip() + '\n'
    if heading := HEADING_ID.match(rest):
        ids.append(heading.group(2))
        rest = heading.group(1) + '\n'
    if ids and (rest.lstrip().startswith('#') or not rest.strip()):
        return ids, rest if rest.strip() else ''
    return [], line


def first_heading_level(source):
    fence = None
    for line in source.splitlines():
        match = FENCE.match(line)
        if fence:
            fence = None if match and match.group(1).startswith(fence) else fence
        elif match:
            fence = match.group(1)
        elif heading := re.match(r'(#{1,6})\s', line):
            return len(heading.group(1))
    return None


def directory_nav(docs, folder, filename):
    """Build a nav out of a folder, following the awesome-pages nav files."""
    nav_file = folder / filename if filename else None
    items = (read_config(nav_file).get('nav') if nav_file and nav_file.is_file() else None) or ['...']
    children = sorted((path for path in folder.iterdir() if not path.name.startswith(('.', '_build'))
                       and (path.suffix == '.md' or path.is_dir() and any(path.rglob('*.md')))),
                      key=lambda path: (path.name != 'index.md', path.name))
    listed = {next(iter(item.values())) if isinstance(item, dict) else item for item in items}
    nav = []
    for item in items:
        title, name = next(iter(item.items())) if isinstance(item, dict) else (None, item)
        if str(name).startswith('...'):
            nav += [entry for child in children if child.name not in listed
                    for entry in directory_nav_entry(docs, child, None, filename)]
        else:
            nav += directory_nav_entry(docs, folder / name, title, filename) if '://' not in name else [item]
    return nav


def directory_nav_entry(docs, path, title, filename):
    if path.is_dir():
        return [{title or path.name.replace('-', ' ').replace('_', ' ').capitalize():
                 directory_nav(docs, path, filename)}]
    if path.suffix != '.md':
        logger.warning('Nav entry is not a Markdown page, skipped: %s', path)
        return []
    page = posix_relpath(path, docs)
    return [{title: page} if title else page]


def nav_title(title):
    return re.sub(r'<[^>]+>', '', title).strip('* ') if title else title


def posix_relpath(path, start):
    return Path(os.path.relpath(path, start)).as_posix()


def directive(name, title, body, options=()):
    char = '~' if '`' in title else '`'
    longest = max((len(m.group()) for m in re.finditer(re.escape(char) + '+', body)), default=2)
    fence = char * max(3, longest + 1)
    header = f'{fence}{{{name}}}' + (f' {title}' if title else '') + '\n'
    return header + ''.join(f'{option}\n' for option in options) + '\n' + body + fence + '\n\n'


def convert_markdown(source, snippet_base=None, current_file=None, includes=None, explicit_ids=(), terms=(),
                     title=None):
    front = ''
    if source.startswith('---\n') and (end := source.find('\n---\n', 4)) > 0:
        front, source = source[:end + 5], source[end + 5:]
    source = SPAN_ATTRS.sub(r'\1}', source)
    if title and first_heading_level(source) != 1:
        source = f'# {title}\n\n' + source
    terms = {} if '{glossary}' in source else {term.lower(): term for term in terms}
    alternatives = '|'.join(re.escape(term) for term in sorted(terms.values(), key=len, reverse=True))
    pattern = re.compile(rf'(?<![\w-])(?:{alternatives})(?![\w-])', re.IGNORECASE) if terms else None
    seen = set()

    def term_role(match):
        text = match.group()
        if text.lower() in seen:
            return text
        seen.add(text.lower())
        term = terms[text.lower()]
        return f'{{term}}`{text}`' if text == term else f'{{term}}`{text} <{term}>`'

    def block_body(lines, i, indent):
        body = []
        while i < len(lines) and (not lines[i].strip() or lines[i].startswith(indent + '    ')):
            body.append(lines[i][len(indent) + 4:] if lines[i].strip() else '\n')
            i += 1
        return ''.join(convert(body)).strip('\n') + '\n', i

    def convert(lines):
        output, fence, i = [], None, 0
        while i < len(lines):
            line = lines[i]
            i += 1
            match = FENCE.match(line)
            if fence:
                if match and match.group(1).startswith(fence):
                    fence = None
            elif match:
                fence = match.group(1)
                if language := LANGUAGES.get(match.group(2)):
                    line = line.replace(match.group(2), language, 1)
            if fence or match:
                output.append(line)
                continue
            snippet = SNIPPET.match(line)
            if snippet and snippet_base:
                indent, reference = snippet.groups()
                name, _, section = reference.partition(':')
                target = (snippet_base / name).resolve()
                if target.is_file():
                    includes.add(target)
                    options = [f':start-after: <!-- --8<-- [start:{section}] -->',
                               f':end-before: <!-- --8<-- [end:{section}] -->'] if section else []
                    include = f'```{{include}} {posix_relpath(target, current_file.parent)}'
                    output += [f'{indent}{item}\n' for item in (include, *options, '```')]
                    continue
                logger.warning('Snippet not found: %s', target)
            if api := MKDOCSTRINGS.match(line):
                while i < len(lines) and lines[i].startswith(api.group(1) + '    '):
                    i += 1
                output.append(f'{api.group(1)}```{{eval-rst}}\n{api.group(1)}.. automodule:: {api.group(2)}\n'
                              f'{api.group(1)}   :members:\n{api.group(1)}```\n')
                continue
            block = BLOCK.match(line)
            if block:
                indent, marker, kind, title = block.groups()
                if marker.startswith('==='):
                    tabs = []
                    while True:
                        body, i = block_body(lines, i, indent)
                        tabs.append(directive('tab-item', block.group(4) or block.group(3) or '', body))
                        block = BLOCK.match(lines[i]) if i < len(lines) else None
                        if not (block and block.group(1) == indent and block.group(2).startswith('===')):
                            break
                        i += 1
                    rendered = directive('tab-set', '', ''.join(tabs))
                else:
                    kind = kind or 'note'
                    body, i = block_body(lines, i, indent)
                    if kind in ADMONITIONS and title is None:
                        rendered = directive(kind, '', body)
                    else:
                        rendered = directive('admonition', title or kind.capitalize(), body, [f':class: {kind}'])
                    if marker.startswith('???'):
                        rendered = directive('collapsible', title or kind.capitalize(), rendered)
                output += [indent + item if item.strip() else item for item in rendered.splitlines(keepends=True)]
                continue
            prose = pattern and not line.lstrip().startswith(('#', ':', '<!--'))
            ids, line = split_targets(line)
            line = ANCHOR.sub(lambda m: f'[]{{#{m.group(1) or m.group(2)}}}', line)
            line = ATTR.sub('', ICON.sub('', line))
            line = THEME_IMAGE.sub(r'\1\3){.only-\2}', line)
            line = ID_LINK.sub(lambda m: f'](#{m.group(1)})' if m.group(1) in explicit_ids else m.group(), line)
            if prose:
                parts = PROTECTED.split(line)
                line = ''.join(part if n % 2 else pattern.sub(term_role, part) for n, part in enumerate(parts))
            output.append(''.join(f'({target})=\n' for target in ids) + line)
        return output

    return front + ''.join(convert(source.splitlines(keepends=True)))


def write_toctrees(docs, nav, glossary):
    """Append hidden toctrees to the pages owning each nav entry, sections without page become captions."""
    blocks = {}
    parents = {0: ('index', None)}
    for entry in walk_nav(nav):
        owner, caption = parents[entry.level - 1]
        if entry.path is None:
            parents[entry.level] = (owner, nav_title(entry.title))
            continue
        doc = entry.path.removesuffix('.md')
        parents[entry.level] = (doc, None)
        if entry.path == 'index.md':
            continue
        target = entry.path if '://' in entry.path else '/' + doc
        groups = blocks.setdefault(owner, [])
        if not groups or groups[-1][0] != caption:
            groups.append((caption, []))
        title = nav_title(entry.title)
        groups[-1][1].append(f'{title} <{target}>' if title else target)
    if glossary:
        blocks.setdefault('index', []).append((None, ['Glossary </glossary>']))
    for doc, groups in blocks.items():
        path = docs / f'{doc}.md'
        if not path.is_file():
            logger.warning('Nav page not found: %s', path)
            continue
        with path.open('a', encoding='utf-8') as f:
            for caption, entries in groups:
                f.write('\n```{toctree}\n:hidden:\n' + (f':caption: {caption}\n' if caption else '')
                        + '\n' + '\n'.join(entries) + '\n```\n')


def write_glossary(docs, base, auto_append):
    """Convert the abbreviation files to a glossary in place, included by the site glossary page."""
    terms, shared = [], []
    for path in (base / name for name in auto_append):
        if not path.is_file():
            continue
        text = path.read_text(encoding='utf-8')
        abbreviations = {}
        for match in ABBR.finditer(text):
            abbreviations.setdefault(match.group(1).lower(), match.groups())
        if abbreviations:
            entries = ''.join(f'{term}\n    {definition}\n\n' for term, definition in abbreviations.values())
            text = f'# Glossary\n\n```{{glossary}}\n:sorted:\n\n{entries}```\n'
            path.write_text(text, encoding='utf-8')
        if '{glossary}' in text:
            terms += GLOSSARY_TERM.findall(text)
            shared.append(path)
    if shared and not (docs / GLOSSARY).exists():
        (docs / GLOSSARY).write_text(
            ''.join(f'```{{include}} {posix_relpath(path, docs)}\n```\n' for path in shared), encoding='utf-8')
    return terms


def mark_orphans(pages):
    for page in pages:
        text = page.read_text(encoding='utf-8')
        text = text[4:] if text.startswith('---\n') else '---\n\n' + text
        page.write_text('---\norphan: true\n' + text, encoding='utf-8')


def upsert_pyproject(path):
    """Swap the MkDocs dependencies for Sphinx ones, in a Poetry or PEP 621 layout."""
    output, section, in_list, insert, style, changed = [], '', False, None, None, False
    for line in path.read_text(encoding='utf-8').splitlines(keepends=True):
        stripped = line.strip()
        if stripped.startswith('['):
            section = stripped
        elif section == '[project]' and re.match(r'dependencies\s*=\s*\[$', stripped):
            in_list = True
        elif in_list and stripped.startswith(']'):
            in_list, insert, style = False, len(output), '    "{}",\n'
        poetry = section == '[tool.poetry.dependencies]'
        if (poetry or in_list) and MKDOCS_DEPENDENCY.match(line):
            changed = True
            continue
        output.append(line)
        if poetry and stripped:
            insert, style = len(output), '{} = "*"\n'
    if not changed:
        return False
    text = ''.join(output)
    output.insert(insert, ''.join(style.format(name) for name in SPHINX_DEPENDENCIES if name not in text))
    path.write_text(''.join(output), encoding='utf-8')
    return True


def zensical_to_myst(args):
    config_file = args.config or next((Path(name) for name in CONFIG_NAMES if Path(name).is_file()), None)
    if config_file is None or not config_file.is_file():
        logger.error('MkDocs or Zensical config file not found')
        return 1
    config = read_config(config_file)
    root = config_file.resolve().parent
    docs = root / config.get('docs_dir', 'docs')
    if not docs.is_dir():
        logger.error('Documentation directory not found: %s', docs)
        return 1

    extensions = config.get('markdown_extensions', [])
    snippets = option(extensions, 'pymdownx.snippets') or {}
    base = snippets.get('base_path', docs)
    snippet_base = root / (base[0] if isinstance(base, list) else base)
    auto_append = snippets.get('auto_append', [])

    awesome_pages = option(config.get('plugins'), 'awesome-pages')
    nav_filename = (awesome_pages or {}).get('filename', '.pages') if awesome_pages is not None else None
    nav = config.get('nav') or directory_nav(docs, docs, nav_filename)
    titles = {entry.path: nav_title(entry.title) for entry in walk_nav(nav) if entry.path and entry.title}
    nav_pages = {entry.path for entry in walk_nav(nav) if entry.path}

    pages = sorted(path for path in docs.rglob('*.md') if '_build' not in path.relative_to(docs).parts)
    sources = {page.resolve(): page.read_text(encoding='utf-8') for page in pages}
    explicit_ids = {target for source in sources.values() for line in SPAN_ATTRS.sub(r'\1}', source).splitlines()
                    for target in split_targets(line)[0]}
    autodoc = any(MKDOCSTRINGS.match(line) for source in sources.values() for line in source.splitlines())
    glossary = write_glossary(docs, snippet_base, auto_append)
    count, pending, processed = 0, set(pages), set()
    while pending:
        path = pending.pop().resolve()
        if path in processed:
            continue
        processed.add(path)
        source = sources.get(path) or path.read_text(encoding='utf-8')
        includes = set()
        title = None
        if path in sources:
            page = posix_relpath(path, docs.resolve())
            fallback = config.get('site_name', 'Documentation') if page == 'index.md' else path.stem.strip('_').replace('_', ' ')
            title = titles.get(page) or fallback
        result = convert_markdown(source, snippet_base, path, includes, explicit_ids, glossary, title)
        pending |= includes - processed
        if result != source:
            path.write_text(result, encoding='utf-8')
            count += 1
    write_toctrees(docs, nav, glossary)
    mark_orphans(page for page in pages if posix_relpath(page, docs) not in nav_pages | {"index.md"})

    conf = docs / 'conf.py'
    conf_created = not conf.exists()
    if conf_created:
        sphinx_extensions = ['myst_parser', 'adi_doctools']
        sphinx_extensions += ['sphinx.ext.autodoc', 'sphinx.ext.napoleon'] if autodoc else []
        myst_extensions = ['attrs_inline'] + (['dollarmath'] if option(extensions, 'pymdownx.arithmatex') is not None else [])

        def listing(values):
            return ''.join(f'    {value!r},\n' for value in values)

        conf.write_text(
            f"project = {config.get('site_name', 'Documentation')!r}\n"
            f"extensions = [\n{listing(sphinx_extensions)}]\n"
            "html_theme = 'harmonic'\n"
            "myst_heading_anchors = 6\n"
            f"myst_enable_extensions = [\n{listing(myst_extensions)}]\n"
            "exclude_patterns = [\n    '_build',\n]\n",
            encoding='utf-8')
    pyproject = root / 'pyproject.toml'
    pyproject_updated = pyproject.is_file() and upsert_pyproject(pyproject)
    theme = config.get('theme')
    custom_dir = root / theme['custom_dir'] if isinstance(theme, dict) and theme.get('custom_dir') else None

    rel = os.path.relpath
    summary = [f'Conversion complete of {rel(docs)}:', f'  {count} Markdown converted']
    if conf_created:
        summary.append(f"  Sphinx's configuration {rel(conf)} created")
    if glossary:
        summary.append(f"  Abbreviations in {', '.join(auto_append)} converted to {rel(docs / GLOSSARY)}")
    summary += ['', 'Suggested clean-up steps:', f'  git rm {rel(config_file)}']
    if custom_dir and custom_dir.is_dir():
        summary.append(f'  git rm -r {rel(custom_dir)}')
    if nav_filename:
        summary += [f'  git rm {rel(path)}' for path in sorted(docs.rglob(nav_filename))]
    if autodoc:
        summary.append('  install the documented Python package for sphinx.ext.autodoc')
    if pyproject_updated:
        summary.append(f'  {rel(pyproject)} dependencies updated')
    summary += ['', 'Launch the doctools/sphinx live server with:', f'  adoc serve -d {rel(docs)}',
                '', 'with the Graphical Interface:', f'  adoc serve -d {rel(docs)} --gui']
    logger.info('\n'.join(summary))
    return 0
