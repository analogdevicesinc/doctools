import shutil
import sys
from pathlib import Path

import pytest
from lxml import html

from adi_doctools.cli import entry_point
from adi_doctools.cli.zensical_to_latex import combine_pages, read_config


@pytest.fixture
def built_site(tmp_path):
    site = tmp_path / 'site'
    (site / 'guide').mkdir(parents=True)
    (site / 'figure 1.png').write_bytes(b'image fixture')
    (site / 'index.html').write_text('''
        <main class="md-content"><article class="md-content__inner">
          <!-- Page heading -->
          <h1 id="home">Home<a class="headerlink">¶</a></h1>
          <div class="admonition note"><p class="admonition-title">Read me</p><p>Body</p></div>
          <div class="tabbed-set"><div class="tabbed-labels"><label>Linux</label><label>macOS</label></div>
            <div class="tabbed-content"><div class="tabbed-block"><p>First</p></div>
              <div class="tabbed-block"><p>Second</p></div></div></div>
          <div class="highlight language-bash"><pre><span>echo</span> hi\n</pre></div>
          <a href="guide/index.html#detail">Details</a>
          <a href="unlisted/#fragment">Outside the PDF</a>
          <img src="https://example.test/remote.png">
          <img src="figure%201.png#only-dark"><img src="figure%201.png" width="300">
          <table><tr><th>A</th><th>B</th></tr><tr><td>Short</td><td>Much longer content</td></tr></table>
        </article></main>
    ''', encoding='utf-8')
    (site / 'guide' / 'index.html').write_text('''
        <article><h1>Guide</h1><h6 id="detail">A <em>deep</em> heading</h6>
          <ol><li>Choose an option.
            <a href="#detail">Local fragment</a><a href="../#home">Back</a>
            <img src="../figure%201.png" data-height-in="2.00">
          </li></ol>
        </article>
    ''', encoding='utf-8')
    (site / 'tour').mkdir()
    (site / 'tour' / 'index.html').write_text('<article><h1>Tour</h1></article>', encoding='utf-8')
    config = tmp_path / 'mkdocs.yml'
    config.write_text('''
site_name: Test manual
site_description: Test subtitle
site_dir: !ENV [ADOC_TEST_SITE, site]
site_url: https://example.test/manual/
markdown_extensions:
  - pymdownx.emoji:
      emoji_index: !!python/name:material.extensions.emoji.twemoji
nav:
  - Home: index.md
  - Guide:
      - Start: guide/index.md
  - Guide:
      - tour.md
      - External: https://example.test
''', encoding='utf-8')
    return config, site


def test_combined_site_rewrites_content_and_assets(built_site, tmp_path):
    config, site = built_site
    out = tmp_path / 'out'
    out.mkdir()
    combine_pages(read_config(config), site, out)
    doc = html.parse(out / 'combined.html')
    assert doc.xpath('//h1/@id') == ['p-index', 's-guide', 's-guide-2']
    assert doc.xpath('//h2/@id') == ['p-guide-index', 'p-tour']
    assert doc.xpath('//*[@id="p-guide-index--detail"]/p/strong/em/text()') == ['deep']
    assert doc.xpath('//a/@href') == [
        '#p-guide-index--detail', 'https://example.test/manual/unlisted/#fragment',
        '#p-guide-index--detail', '#p-index--home',
    ]
    assert doc.xpath('//div[@data-title="Read me"]/p/text()') == ['Body']
    assert doc.xpath('//div[@class="tabs"]/p/strong/text()') == ['Linux', 'macOS']
    assert doc.xpath('//pre[@class="bash"]/code/text()') == ['echo hi']
    assert len(doc.xpath('//table/colgroup/col')) == 2
    assert doc.xpath('//img/@src') == ['assets/image-1.png'] * 2
    assert not doc.xpath('//img/@width')
    assert (out / 'assets' / 'image-1.png').read_bytes() == b'image fixture'


def test_toml_config(tmp_path):
    config = tmp_path / 'zensical.toml'
    config.write_text('[project]\nsite_name = "Manual"\nnav = [{Home = "index.md"}]\n', encoding='utf-8')
    assert read_config(config) == {'site_name': 'Manual', 'nav': [{'Home': 'index.md'}]}


def test_cli_requires_built_site(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    Path('mkdocs.yml').write_text('nav: [index.md]\n', encoding='utf-8')
    monkeypatch.setattr('sys.argv', ['adoc', 'misc', 'zensical-to-latex'])
    with pytest.raises(SystemExit) as exc:
        entry_point()
    assert exc.value.code == 1
    assert not Path('_build').exists()


@pytest.mark.skipif(shutil.which('pandoc') is None, reason='Pandoc is not installed')
def test_cli_writes_self_contained_latex(built_site, monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr('sys.argv', ['adoc', 'misc', 'zensical-to-latex', '-f', 'mkdocs.yml', '--version', '1.0'])
    with pytest.raises(SystemExit) as exc:
        entry_point()
    assert exc.value.code == 0

    out = Path('_build/latex')
    tex = (out / 'document.tex').read_text(encoding='utf-8')
    assert r'\label{p-guide-index--detail}' in tex
    assert r'\label{p-index--home}' in tex
    assert 'Test subtitle' in tex and '1.0' in tex
    assert r'\begin{adiadmonition}{adm-note}{Read me}{\faInfoCircle}' in tex
    assert r'\Needspace*{\dimexpr 2.00in+3\baselineskip\relax}Choose an option.' in tex
    image_lines = [line for line in tex.splitlines() if 'assets/image-1.png' in line]
    assert image_lines and all(r'\hfil\penalty0\hfilneg{}' in line for line in image_lines)
    assert str(tmp_path) not in tex
    assert (out / '_cover.pdf').read_bytes().startswith(b'%PDF-')
    assert 'latexmk -xelatex' in (out / 'Makefile').read_text(encoding='utf-8')


def gif_site(tmp_path, gif):
    site = tmp_path / 'site'
    site.mkdir()
    (site / 'anim.gif').write_bytes(gif)
    (site / 'index.html').write_text(
        '<article><h1>Home</h1><img src="anim.gif"></article>', encoding='utf-8')
    config = tmp_path / 'mkdocs.yml'
    config.write_text('site_name: Test manual\nnav:\n  - Home: index.md\n', encoding='utf-8')
    out = tmp_path / 'out'
    out.mkdir()
    return config, site, out


def test_gif_is_converted_to_png(monkeypatch, tmp_path):
    Image = pytest.importorskip('PIL.Image')
    frames = [Image.new('RGB', (4, 2), color) for color in ('red', 'blue')]
    gif = tmp_path / 'source.gif'
    frames[0].save(gif, save_all=True, append_images=frames[1:])
    monkeypatch.setattr(shutil, 'which', lambda name: None)
    config, site, out = gif_site(tmp_path, gif.read_bytes())
    combine_pages(read_config(config), site, out)
    doc = html.parse(out / 'combined.html')
    assert doc.xpath('//img/@src') == ['assets/image-1.png']
    with Image.open(out / 'assets' / 'image-1.png') as png:
        assert png.format == 'PNG'
        assert png.convert('RGB').getpixel((0, 0)) == (255, 0, 0)


def test_gif_without_converter_is_dropped(monkeypatch, tmp_path):
    monkeypatch.setattr(shutil, 'which', lambda name: None)
    monkeypatch.setitem(sys.modules, 'PIL', None)
    config, site, out = gif_site(tmp_path, b'GIF89a\x04\x00\x02\x00')
    combine_pages(read_config(config), site, out)
    doc = html.parse(out / 'combined.html')
    assert not doc.xpath('//img')
    assert not list((out / 'assets').glob('*'))
