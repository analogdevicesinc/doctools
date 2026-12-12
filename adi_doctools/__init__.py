import importlib.util
import sys
from os import getenv, path
from typing import ClassVar

from packaging.version import InvalidVersion, Version
from sphinx import __version__ as __sphinx_version__
from sphinx.transforms.post_transforms.images import ImageConverter
from sphinx.util import logging

from .directive import setup as directive_setup
from .lut import get_lut
from .monkeypatch import monkeypatch_figure_numbers, monkeypatch_singlehtml_builder
from .role import setup as role_setup
from .role.interref import (
    interref_private_repos_apply,
    interref_repos_apply,
    interref_repos_assert,
)
from .theme import (
    get_pygments_theme,
    latex_config,
    navigation_tree,
    wrap_elements,
    write_pygments_css,
)
from .theme import names as theme_names
from .theme import setup as theme_setup
from .transforms import setup as transforms_setup

if importlib.util.find_spec('cairosvg'):
    import cairosvg

__version__ = "0.5.6"

logger = logging.getLogger(__name__)


class CairoSvgConverter(ImageConverter):
    conversion_rules: ClassVar = [
        ('image/svg+xml', 'application/pdf'),
    ]

    def is_available(self):
        if self.app.builder.name == 'latex' and 'cairosvg' not in sys.modules:
            logger.warning("'cairosvg' is not installed, svg to pdf conversion disabled.")
            return False
        return True

    def handle(self, node):
        uri = node['uri']
        super().handle(node)
        if node['uri'] == uri:
            logger.warning('image %s failed to convert to pdf', uri,
                           location=node)
            node.parent.remove(node)

    def convert(self, _from, _to):
        try:
            cairosvg.svg2pdf(url=str(_from), write_to=str(_to))
            return True
        except Exception as exc:  # noqa: BLE001
            logger.warning('convert exited with error: \n[stderr]\n%r\n[stdout]\n%r', _from, exc)
            return False


def get_navigation_tree(app, context, pagename):
    # The navigation tree, generated from the sphinx-provided ToC tree.
    if "toctree" in context:
        toctree = context["toctree"]
        toctree_html = toctree(
            collapse=False,
            titles_only=True,
            maxdepth=-1,
            includehidden=True,
        )
    else:
        toctree_html = ""

    return navigation_tree(app, toctree_html,
                           context['content_root'], pagename)


def html_page_context(app, pagename, templatename, context, doctree):
    ret = get_navigation_tree(app, context, pagename)
    (context["toc_tree"],
     context["repotoc_tree"],
     context["repotoc_current_name"],
     context["repotoc_current"]) = ret

    metadata = app.env.metadata[pagename]
    body_class = metadata.get('body-class', '')
    if app.builder.name == 'singlehtml':
        body_class = (body_class + " singlehtml").strip()
    context['body_class'] = body_class


def config_inited(app, config):
    """
    Called only when adi_doctools is present in the extensions list.
    Can be used to adjust features when using other themes.
    Is required for manipulating config values in some cases.
    """
    app.lut = get_lut()
    interref_repos_apply(config)
    interref_private_repos_apply(config)
    # colorrows activates colortbl which sets \CT@everycr; this may cause an
    # infinite \everycr recursion inside tabulary's measurement pass under xelatex.
    if 'colorrows' in config.latex_table_style:
        config.latex_table_style = [s for s in config.latex_table_style if s != 'colorrows']


def builder_inited(app):
    config = app.config

    if config.numfig_per_doc:
        monkeypatch_figure_numbers()

    if (Version(__sphinx_version__) >= Version("8.2.0") and
        app.builder.name == 'singlehtml'):
        monkeypatch_singlehtml_builder()

    if not hasattr(app, 'lut'):
        app.lut = get_lut()
    interref_repos_assert(config)

    # Inject version value, environment entry has higher precedence
    doc_version = getenv("ADOC_DOC_VERSION", default=None)
    if doc_version is not None:
        try:
            doc_version = 'v'+str(Version(doc_version))
        except InvalidVersion:
            pass
        config.version = doc_version
    # Parameter to enable PDF output tweaks
    config.no_collections = getenv("ADOC_NO_COLLECTIONS") is not None

    # Default repository as project if not provided
    if config.repository is None:
        config.repository = config.project

    if app.builder.format == 'html':
        theme_path = path.join(path.dirname(__file__), 'theme', 'harmonic')
        app.config.html_static_path.append(path.join(theme_path, 'static_common'))
        if app.env.config.core_repo:
            app.config.html_static_path.append(
                path.join(path.dirname(__file__), 'theme', 'harmonic', 'static_core')
            )
        # Add bundled JavaScript if current theme is from this extension.
        if app.env.config.html_theme in theme_names:
            app.add_js_file("app.umd.js", priority=500, loading_method="async")
            app.config.html_permalinks_icon = ""
            get_pygments_theme(app)
        else:
            app.add_css_file("third-party.css", priority=500)

    if app.builder.name == 'latex':
        latex_config(app)


def env_updated(app, env):
    """
    Expire read doctrees cached by ``env.get_doctree()``.

    ``env._pickled_doctree_cache`` and ``env.master_doctree`` are caches per
    Sphinx app, never invalidated.
    """
    all_docs = env.all_docs
    previous = getattr(app, '_doctree_read_stamps', None)
    app._doctree_read_stamps = dict(all_docs)
    if previous is None:
        stale = {env.config.root_doc}
    else:
        stale = {d for d, stamp in all_docs.items() if previous.get(d) != stamp}
        if not stale:
            return

    cache = getattr(env, '_pickled_doctree_cache', None)
    if cache is not None:
        for docname in stale:
            cache.pop(docname, None)
    if env.config.root_doc in stale:
        env.__dict__.pop('master_doctree', None)


def write_toctree_html(app):
    """
    Generate toctree HTML, used for dev-pool.
    """
    from sphinx.environment.adapters.toctree import TocTree

    toctree_html = TocTree(app.env).get_toctree_for(
        app.env.config.root_doc, app.builder,
        collapse=False,
        titles_only=True,
        maxdepth=-1,
        includehidden=True
    )
    if toctree_html is not None:
        toc_tree, _, _, _ = navigation_tree(
            app, app.builder.render_partial(toctree_html)['fragment'],
            './', 'index')
        toctree_file = path.join(app.builder.outdir, '_toctree.html')
        with open(toctree_file, 'w', encoding='utf-8') as f:
            f.write(toc_tree)


def build_finished(app, exc):
    """
    Injects assets.
    It's the last resort, prefer adding the files to the theme static folder,
    since they are auto copied to _assets by sphinx.
    It is used for:
    * Add the Author Mode's pooling mode's JavaScript.
    * Add directive/role CSS for third party themes.
    * ESD Warning SVG
    """
    def copy_asset(app, uri):
        from sphinx.util.fileutil import copy_asset_file

        src_uri = path.join(path.dirname(__file__), 'miscellaneous', uri)
        build_uri = path.join(app.builder.outdir, '_static', uri)
        copy_asset_file(src_uri, build_uri)

    if app.builder.format == 'html' and not exc:
        write_toctree_html(app)

        if app.env.config.html_theme not in theme_names:
            copy_asset(app, "third-party.css")
        else:
            write_pygments_css(app)

        copy_asset(app, "esd-warning.svg")


def doctree_resolved_remove_screen_only(app, doctree, docname):
    """Strip screen-only elements from latex build, including
    dark mode alternatives."""
    if app.builder.format == 'html':
        return
    from docutils import nodes
    for node in list(doctree.findall(nodes.Element)):
        classes = node.get('classes', [])
        if 'only-screen' in classes or 'only-dark' in classes:
            node.parent.remove(node)


def setup(app):
    for setup in theme_setup:
        setup(app)
    for setup in directive_setup:
        setup(app)
    for setup in role_setup:
        setup(app)
    for setup in transforms_setup:
        setup(app)

    app.add_post_transform(wrap_elements)
    app.add_post_transform(CairoSvgConverter)

    app.connect("config-inited", config_inited)
    app.connect("builder-inited", builder_inited)
    app.connect("env-updated", env_updated)
    app.connect("html-page-context", html_page_context)
    app.connect("doctree-resolved", doctree_resolved_remove_screen_only)
    app.connect("build-finished", build_finished)

    app.add_config_value('numfig_per_doc', False, 'env', [str])

    return {
        "parallel_read_safe": True,
        "parallel_write_safe": True,
        "version": __version__,
    }
