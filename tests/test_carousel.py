from io import StringIO

import pytest
from sphinx.application import Sphinx


@pytest.mark.parametrize('count', [0, 1, 3, 4])
@pytest.mark.parametrize('builder', ['html', 'latex'])
def test_carousel(tmp_path, count, builder):
    source = tmp_path / 'source'
    source.mkdir()
    (source / 'conf.py').write_text(
        'from adi_doctools.directive.common import directive_carousel\n'
        'from adi_doctools.directive.node import node_setup\n'
        'project = "Carousel"\n'
        'def setup(app):\n'
        '    node_setup(app)\n'
        '    app.add_directive("carousel", directive_carousel)\n'
    )
    (source / 'image.svg').write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" width="10" height="10">'
        '<rect width="10" height="10"/></svg>'
    )
    items = ''.join(
        f'\n   .. figure:: image.svg\n\n      Caption {index}.\n'
        for index in range(count)
    )
    (source / 'index.rst').write_text(
        'Carousel\n========\n\n.. carousel::\n   :class: custom\n'
        + items + '\nAfter carousel.\n'
    )
    output = tmp_path / builder
    app = Sphinx(str(source), str(source), str(output),
                 str(tmp_path / 'doctrees'), builder,
                 status=StringIO(), warning=StringIO(), freshenv=True)
    app.build()
    assert app.statuscode == 0
    if builder == 'html':
        result = (output / 'index.html').read_text()
        assert '<div class="carousel custom">' in result
        assert 'minipage' not in result
    else:
        result = (output / 'carousel.tex').read_text()
        assert result.count(r'\begin{minipage}[t]{0.48\linewidth}') == count
        assert result.count(r'\end{minipage}') == count
        assert result.count(r'\hfill') == count // 2
        assert result.count(r'\captionof{figure}') == count
        assert r'\begin{figure}' not in result
    for index in range(count):
        assert f'Caption {index}.' in result
    assert 'After carousel.' in result
