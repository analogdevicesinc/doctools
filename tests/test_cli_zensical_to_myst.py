from pathlib import Path

import pytest

from adi_doctools.cli import entry_point
from adi_doctools.cli.zensical_to_myst import convert_markdown, upsert_pyproject


def test_blocks():
    source = '''=== "Linux"

    !!! note "Careful"
        ```bash
        echo '!!! note'
        ```

=== "macOS"
    Two

??? warning 'Why `X` first"
    Careful

!!! tip
    Plain

After.
'''
    result = convert_markdown(source)
    assert result.count('{tab-set}') == 1
    assert '{tab-item} Linux' in result and '{tab-item} macOS' in result
    assert '{admonition} Careful\n:class: note' in result
    assert "echo '!!! note'" in result
    assert '{collapsible} Why `X` first' in result
    assert '~~~{admonition} Why `X` first\n:class: warning' in result
    assert '```{tip}\n\nPlain\n```' in result
    assert result.endswith('\nAfter.\n')


def test_inline():
    source = (
        '## Heading {#custom}\n\n'
        '[:octicons-link-external-24: Link](url){:target="_blank"}\n'
        '![a](img/x.png#only-dark "T")\n'
        '[x](page.md#custom) [y](page.md#plain)\n'
        '```cmd\nvol\n```\n'
        '### Solvers <a name="Solvers"></a>\n'
        '[]{#sec:x\nlabel="sec:x"}\n'
        'Inline <a id="here"></a> anchor.\n'
        '::: pkg.module\n    options:\n      show_source: true\n'
    )
    assert convert_markdown(source, explicit_ids={'custom'}, title='Page') == (
        '# Page\n\n(custom)=\n## Heading\n\n'
        '[Link](url)\n'
        '![a](img/x.png "T"){.only-dark}\n'
        '[x](#custom) [y](page.md#plain)\n'
        '```bat\nvol\n```\n'
        '(Solvers)=\n### Solvers\n'
        '(sec:x)=\n'
        'Inline []{#here} anchor.\n'
        '```{eval-rst}\n.. automodule:: pkg.module\n   :members:\n```\n'
    )


def test_terms():
    source = ('---\ntitle: CFS\n---\n# CFS\n\nUse CFS and Arm. `CFS` [CFS](x.md) CFS again.\n'
              '```\nCFS\n```\n')
    result = convert_markdown(source, terms=['CFS', 'ARM'])
    assert result.startswith('---\ntitle: CFS\n---\n# CFS\n')
    assert 'Use {term}`CFS` and {term}`Arm <ARM>`. `CFS` [CFS](x.md) CFS again.' in result
    assert '```\nCFS\n```\n' in result


def test_upsert_pyproject(tmp_path):
    pep = tmp_path / 'pyproject.toml'
    pep.write_text('[project]\ndependencies = [\n    "mkdocs>=1.6",\n    "lxml",\n]\n', encoding='utf-8')
    assert upsert_pyproject(pep)
    assert pep.read_text(encoding='utf-8') == (
        '[project]\ndependencies = [\n    "lxml",\n    "adi-doctools",\n    "myst-parser",\n]\n')
    assert not upsert_pyproject(pep)


def test_cli(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    Path('mkdocs-a.yml').write_text('''site_name: T
docs_dir: docs/a
theme:
  custom_dir: overrides
markdown_extensions:
  - pymdownx.snippets:
      base_path: docs
      auto_append:
        - glossary.md
nav:
  - Guide:
    - Intro: a.md
    - Sec:
      - sub/index.md
      - B: sub/b.md
    - Deep:
      - C: c.md
    - D: d.md
  - Ext: https://example.test
not_in_nav: |
  hidden.md
''', encoding='utf-8')
    Path('overrides').mkdir()
    Path('pyproject.toml').write_text(
        '[tool.poetry.dependencies]\npython = "^3.10"\nmkdocs = "^1.6"\nmike = "^2"\n\n[build-system]\n',
        encoding='utf-8')
    docs = Path('docs/a')
    (docs / 'sub').mkdir(parents=True)
    Path('docs/glossary.md').write_text('*[ARM]: Core\n\n*[Arm]: Core\n\n*[CFS]: Studio\n', encoding='utf-8')
    Path('docs/shared.md').write_text('!!! note\n    Shared CFS.\n', encoding='utf-8')
    for name in ('a.md', 'c.md', 'd.md', 'sub/index.md', 'sub/b.md', 'hidden.md'):
        (docs / name).write_text('# T\n', encoding='utf-8')
    (docs / 'index.md').write_text('Uses CFS.\n\n--8<-- "shared.md"\n', encoding='utf-8')
    monkeypatch.setattr('sys.argv', ['adoc', 'misc', 'zensical-to-myst', '--config-file', 'mkdocs-a.yml'])
    with pytest.raises(SystemExit) as exc:
        entry_point()
    assert exc.value.code == 0

    def read(path):
        return Path(path).read_text(encoding='utf-8')

    index = read(docs / 'index.md')
    assert index.startswith('# T\n\nUses {term}`CFS`.\n\n```{include} ../shared.md\n```\n')
    assert ':caption: Guide\n\nIntro </a>\nSec </sub/index>\n```' in index
    assert ':caption: Deep\n\nC </c>\n```' in index
    assert ':caption: Guide\n\nD </d>\n```' in index
    assert 'Ext <https://example.test>' in index and 'Glossary </glossary>' in index
    assert 'B </sub/b>' in read(docs / 'sub/index.md')
    assert read(docs / 'hidden.md') == '---\norphan: true\n---\n\n# T\n'
    assert '{note}' in read('docs/shared.md')
    assert read(docs / 'glossary.md') == '```{include} ../glossary.md\n```\n'
    glossary = read('docs/glossary.md')
    assert glossary.count('Core') == 1
    assert '```{glossary}\n:sorted:\n\nARM\n    Core\n\nCFS\n    Studio\n' in glossary
    assert "extensions = [\n    'myst_parser',\n    'adi_doctools',\n]" in read(docs / 'conf.py')
    assert read('pyproject.toml') == (
        '[tool.poetry.dependencies]\npython = "^3.10"\nadi-doctools = "*"\nmyst-parser = "*"\n\n[build-system]\n')


def test_cli_awesome_pages(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    Path('mkdocs.yml').write_text('plugins:\n  - awesome-pages:\n      filename: nav.yml\n'
                                  'markdown_extensions:\n  - pymdownx.arithmatex:\n      generic: true\n',
                                  encoding='utf-8')
    docs = Path('docs')
    (docs / 'guide').mkdir(parents=True)
    (docs / 'nav.yml').write_text('nav:\n  - index.md\n  - Guide: guide\n  - API: api.html\n', encoding='utf-8')
    (docs / 'guide' / 'nav.yml').write_text('nav:\n  - index.md\n  - Second: b.md\n  - ...\n', encoding='utf-8')
    for name in ('index.md', 'unlisted.md', 'guide/index.md', 'guide/a.md', 'guide/b.md'):
        (docs / name).write_text('## Section\n', encoding='utf-8')
    monkeypatch.setattr('sys.argv', ['adoc', 'misc', 'zensical-to-myst'])
    with pytest.raises(SystemExit):
        entry_point()
    index = (docs / 'index.md').read_text(encoding='utf-8')
    assert index.startswith('# Documentation\n\n## Section\n')
    assert '\nGuide </guide/index>\n' in index and 'api.html' not in index
    assert '\nSecond </guide/b>\n/guide/a\n' in (docs / 'guide' / 'index.md').read_text(encoding='utf-8')
    assert (docs / 'guide' / 'b.md').read_text(encoding='utf-8').startswith('# Second\n')
    assert (docs / 'unlisted.md').read_text(encoding='utf-8').startswith('---\norphan: true\n---\n\n# unlisted\n')
    assert "'dollarmath'," in (docs / 'conf.py').read_text(encoding='utf-8')
