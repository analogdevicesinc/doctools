from lxml import etree
from sphinx.util import logging

logger = logging.getLogger(__name__)

_FLOWROOT = '{http://www.w3.org/2000/svg}flowRoot'


def svg_to_pdf(source, output):
    """
    Convert an SVG file to PDF with cairosvg.

    Strip flowRoot if encountered, since cairosvg defaults it to a black fill,
    and browsers don't render it.
    """
    from cairosvg import svg2pdf

    tree = etree.parse(str(source), etree.XMLParser(huge_tree=True))
    flowroots = list(tree.iter(_FLOWROOT))
    if flowroots:
        logger.warning('%s: %d has flowRoot unsupported by browsers and cairosvg, '
                       'patched as regular text',
                       source, len(flowroots))
    for node in flowroots:
        node.getparent().remove(node)
    svg2pdf(bytestring=etree.tostring(tree), url=str(source), write_to=str(output))
