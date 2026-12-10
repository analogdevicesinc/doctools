"""Tests for the search CLI command."""
import json
from contextlib import ExitStack
from io import BytesIO, TextIOWrapper
from types import SimpleNamespace
from unittest.mock import MagicMock, patch
from urllib.error import HTTPError
from urllib.request import Request

import pytest
from packaging.version import Version
from sphinx import __version__ as __sphinx_version__

from adi_doctools.cli import search as search_module
from adi_doctools.cli.search import search


@pytest.fixture(autouse=True)
def isolate_search_cache(tmp_path, monkeypatch):
    monkeypatch.setattr(search_module, 'CACHE_DIR', tmp_path)
    monkeypatch.setattr(search_module, '_results_cache', search_module.SearchResultsCache(tmp_path))
    monkeypatch.setattr(search_module, 'fetch_last_modified', lambda url: None)


SAMPLE_SEARCHINDEX = '''Search.setIndex({
    "docnames": ["index", "tutorial", "api"],
    "filenames": ["index.html", "tutorial.html", "api.html"],
    "titles": ["Welcome", "Tutorial", "API Reference"],
    "alltitles": {
        "Welcome": [[0, null]],
        "Tutorial": [[1, null]],
        "Getting Started": [[1, "getting-started"]],
        "API Reference": [[2, null]]
    },
    "titleterms": {
        "welcom": [0],
        "tutori": [1],
        "start": [1],
        "api": [2],
        "refer": [2]
    },
    "terms": {
        "welcom": [0],
        "tutori": [1],
        "start": [1],
        "api": [2],
        "refer": [2],
        "exampl": [1]
    }
})'''


def mock_urlopen_searchindex(url_or_request, timeout=None):
    """Mock urlopen to return searchindex.js or handle HEAD requests."""
    mock_response = MagicMock()

    is_head_request = isinstance(url_or_request, Request) and url_or_request.method == 'HEAD'

    if is_head_request:
        mock_response.read.return_value = b''
    else:
        mock_response.read.return_value = SAMPLE_SEARCHINDEX.encode('utf-8')

    mock_response.__enter__.return_value = mock_response
    mock_response.__exit__.return_value = None

    headers_dict = {'Last-Modified': 'Mon, 01 Jan 2024 00:00:00 GMT'}
    mock_response.headers = MagicMock()
    mock_response.headers.get = lambda key, default=None: headers_dict.get(key, default)

    return mock_response


def mock_fetch_inventory(*args, **kwargs):
    """Mock Sphinx's _fetch_inventory to return empty inventory (Sphinx < 9.0.0)."""
    mock_inv = MagicMock()
    mock_inv.data = {}  # Empty inventory - no intersphinx refs
    return mock_inv


def mock_fetch_inventory_data(*args, **kwargs):
    """Mock Sphinx's _fetch_inventory_data (Sphinx >= 9.0.0)."""
    # Return (raw_data, target_uri)
    return (b'', '')


def mock_load_inventory(*args, **kwargs):
    """Mock Sphinx's _load_inventory (Sphinx >= 9.0.0)."""
    mock_inv = MagicMock()
    mock_inv.data = {}  # Empty inventory - no intersphinx refs
    return mock_inv


def test_cli_search_basic(monkeypatch, capsys):
    """Test basic search functionality with --url."""
    monkeypatch.setattr('sys.argv', ['pytest', '--url', 'https://example.com/searchindex.js', '--limit', '3', 'tutorial'])

    with ExitStack() as stack:
        stack.enter_context(patch('adi_doctools.cli.search.urlopen', side_effect=mock_urlopen_searchindex))
        stack.enter_context(patch('adi_doctools.cli.search.save_to_cache'))
        stack.enter_context(patch('adi_doctools.cli.search.save_inventory_to_cache'))

        if Version(__sphinx_version__) < Version('9.0.0'):
            stack.enter_context(patch('adi_doctools.cli.search._fetch_inventory', side_effect=mock_fetch_inventory))
        else:
            stack.enter_context(patch('adi_doctools.cli.search._fetch_inventory_data', side_effect=mock_fetch_inventory_data))
            stack.enter_context(patch('adi_doctools.cli.search._load_inventory', side_effect=mock_load_inventory))

        try:
            search()
            exit_code = 0
        except SystemExit as e:
            exit_code = e.code if e.code is not None else 0

    captured = capsys.readouterr()
    assert exit_code == 0
    assert 'Tutorial' in captured.out
    assert 'example.com' in captured.out


def test_cli_search_no_results(monkeypatch, capsys):
    """Test search with no matching results."""
    monkeypatch.setattr('sys.argv', ['pytest', '--url', 'https://example.com/searchindex.js', '--limit', '3', 'nonexistent'])

    with ExitStack() as stack:
        stack.enter_context(patch('adi_doctools.cli.search.urlopen', side_effect=mock_urlopen_searchindex))
        stack.enter_context(patch('adi_doctools.cli.search.save_to_cache'))
        stack.enter_context(patch('adi_doctools.cli.search.save_inventory_to_cache'))

        if Version(__sphinx_version__) < Version('9.0.0'):
            stack.enter_context(patch('adi_doctools.cli.search._fetch_inventory', side_effect=mock_fetch_inventory))
        else:
            stack.enter_context(patch('adi_doctools.cli.search._fetch_inventory_data', side_effect=mock_fetch_inventory_data))
            stack.enter_context(patch('adi_doctools.cli.search._load_inventory', side_effect=mock_load_inventory))

        try:
            search()
            exit_code = 0
        except SystemExit as e:
            exit_code = e.code if e.code is not None else 0

    captured = capsys.readouterr()
    assert exit_code == 0
    assert 'No results found' in captured.out


def test_cli_search_multiple_terms(monkeypatch, capsys):
    """Test search with multiple query terms."""
    monkeypatch.setattr('sys.argv', ['pytest', '--url', 'https://example.com/searchindex.js', '--limit', '3', 'getting', 'started'])

    with ExitStack() as stack:
        stack.enter_context(patch('adi_doctools.cli.search.urlopen', side_effect=mock_urlopen_searchindex))
        stack.enter_context(patch('adi_doctools.cli.search.save_to_cache'))
        stack.enter_context(patch('adi_doctools.cli.search.save_inventory_to_cache'))

        if Version(__sphinx_version__) < Version('9.0.0'):
            stack.enter_context(patch('adi_doctools.cli.search._fetch_inventory', side_effect=mock_fetch_inventory))
        else:
            stack.enter_context(patch('adi_doctools.cli.search._fetch_inventory_data', side_effect=mock_fetch_inventory_data))
            stack.enter_context(patch('adi_doctools.cli.search._load_inventory', side_effect=mock_load_inventory))

        try:
            search()
            exit_code = 0
        except SystemExit as e:
            exit_code = e.code if e.code is not None else 0

    captured = capsys.readouterr()
    assert exit_code == 0
    assert 'Tutorial' in captured.out or 'Getting Started' in captured.out


@pytest.fixture
def mock_sites(monkeypatch):
    pages, inventories, requests = {}, {}, []

    def urlopen(url, timeout=None):
        requests.append(url)
        if url not in pages:
            raise HTTPError(url, 404, 'Not Found', {}, None)
        response = BytesIO(pages[url].encode('utf-8'))
        response.headers = {}
        return response

    monkeypatch.setattr(search_module, 'urlopen', urlopen)
    monkeypatch.setattr(search_module, 'fetch_intersphinx_inventory', lambda url, _: inventories.get(url))
    return pages, inventories, requests


def make_index(*documents):
    return 'Search.setIndex(' + json.dumps({
        'docnames': [docname for docname, _ in documents],
        'titles': [title for _, title in documents],
        'alltitles': {title: [[i, None]] for i, (_, title) in enumerate(documents)},
    }) + ')'


def make_inventory(**uris):
    return SimpleNamespace(data={'std:doc': {k: SimpleNamespace(uri=v) for k, v in uris.items()}})


def run(monkeypatch, capsys, *args):
    monkeypatch.setattr('sys.argv', ['adoc', *args])
    search()
    return capsys.readouterr().out.splitlines()


def test_search_all_skips_invalid_index(mock_sites, monkeypatch, capsys, caplog):
    pages, _, requests = mock_sites
    base = search_module.remote_doc
    pages[base + 'hdl/searchindex.js'] = '<html></html>'
    pages[base + 'system-level/searchindex.js'] = make_index(('ad9084', 'AD9084'))

    assert base + 'system-level/ad9084.html' in run(monkeypatch, capsys, 'AD9084')
    assert 'Failed to fetch hdl' in caplog.text
    assert base + 'analogdevicesinc.github.io/searchindex.js' not in requests


def test_search_output_and_fetch(mock_sites, monkeypatch, capsys):
    pages, inventories, requests = mock_sites
    base = search_module.remote_doc + 'system-level/'
    raw = 'https://raw.githubusercontent.com/analogdevicesinc/system-level/refs/heads/main/docs/'
    pages[base + 'searchindex.js'] = make_index(('ad4052/index', 'AD4052'), ('other', 'Other'))
    pages[base + 'ad4052/'] = '<html><body><main><h1>AD4052</h1></main></body></html>'
    pages[raw + 'ad4052/index.rst'] = 'AD4052\n======\n'
    inventories[base] = make_inventory(**{'ad4052/index': 'ad4052/'})

    assert run(monkeypatch, capsys, '--repo', 'system-level', 'AD4052') == [
        '[0] AD4052',
        base + 'ad4052/',
        ':external+system-level:doc:`ad4052/index`',
        '  AD4052',
    ]

    requests.clear()
    output = run(monkeypatch, capsys, '--repo', 'system-level', 'Other', '--fetch', '0')
    assert output[:3] == ['Format: Markdown', 'Document: system-level/ad4052/index', '']
    assert output[4:] == ['# AD4052']
    assert requests == [base + 'ad4052/']

    output = run(monkeypatch, capsys, '--fetch', '0', '--format', 'src')
    assert output[:3] == ['Format: Source (reST)', 'Document: system-level/ad4052/index', '']
    assert output[4:] == ['AD4052', '======']


def test_search_unicode_on_legacy_stdout(mock_sites, monkeypatch):
    pages, _, requests = mock_sites
    url = search_module.remote_doc + 'lnxdsp-adi-meta/ADSP%E2%80%90SC5xx/'
    pages[url] = '<html><body><main><p>ADSP‐SC5xx</p></main></body></html>'
    raw_output = BytesIO()
    with TextIOWrapper(raw_output, encoding='cp1252') as stdout, monkeypatch.context() as mp:
        mp.setattr('sys.stdout', stdout)
        mp.setattr('sys.argv', ['adoc', '--fetch', search_module.remote_doc + 'lnxdsp-adi-meta/ADSP‐SC5xx/'])
        search()
        stdout.flush()
        output = raw_output.getvalue().decode('cp1252')

    assert requests == [url]
    assert r'ADSP\u2010SC5xx' in output
