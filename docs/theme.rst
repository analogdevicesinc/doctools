.. _theme:

Available themes
================

Beyond a sphinx theme, a theme for Doxygen is also available;
this section goes through both.

.. _theme sphinx:

Sphinx theme
------------

A Sphinx theme called *harmonic* (formerly *cosmic*) is available and
is based on ADI's *harmonic* design language.

Shortcuts
~~~~~~~~~

.. tip::

   Depending on your browser and operating system shortcuts, some shortcuts may
   collide with existing ones, due to this, the script provides many alternatives.

``Alt+Shift+ArrowLeft`` goes to the previous page and ``Alt+Shift+ArrowRight``
to the next page. Or ``Alt+Shift+A`` and ``Alt+Shift+D``.
``Ctrl+Alt+Shift+ArrowLeft/Right`` preserves the current page anchor, for example,
if the current section is *project_0.html#details*, ``Ctrl+Alt+Shift+ArrowRight``
goes to *project_1.html#details*, even if *details* does not exist
(same for ``A`` and ``D`` variants).
This feature is useful for batch reviewing sections common to many pages,
e.g. "Supported Devices".

The ``/``, ``Ctrl+K``, ``Alt+K`` key triggers the search bar. In search, Use
``Ctrl+`` incrementing values (1,2,3..B,C...,Z) to select the search locations.
The script skips ``A`` because is a common shortcut to select all text. Double tab
from the focused search box focuses on the first result. ``esc`` exits the search.

.. _theme options:

Theme options
~~~~~~~~~~~~~

As other Sphinx themes, you set doctools theme customization through the *conf.py*.
You add to the ``html_theme_options`` dictionary:

.. code:: python

   html_theme_options = {
       "light_logo": path.join("path", "to", "logo_light.svg"),
       "dark_logo": path.join("path", "to", "logo_dark.svg"),
       "no_index": False,
       "standalone": False,
       "landing_page": False,
   }

For logos in the sidebar, provide a dark and light variant:
If there is no dark variant, provide only ``light_logo``.

To not index the doc in search engines, set ``no_index`` as ``True``, a per-page
option is available using :ref:`theme metadata` as well.

If you desire to disable cross-repository integration, set ``standalone`` as
``True``. This option is not recommended in most cases, since the internal
logic already manages the features on a context/deployment basis, while this
flag will permanently disable the features for a build.

With ``landing_page``, mark the doc as a landing page, this disables search
for the current doc content.

For LaTex, the covers default to white themed, set
``latex_cover_theme = 'dark'``  for dark background.

.. _theme metadata:

Metadata
~~~~~~~~

:external+sphinx:ref:`metadata` are field lists at the top of the file, that
Sphinx parses into document metadata.

Beyond Sphinx special metadata fields, doctools converts some metadata into HTML
meta tags.
The values and their effects are:

* ``no-index``: Appends an
  `"noindex" meta tag <https://developers.google.com/search/docs/crawling-indexing/block-indexing>`__
  to the page, alternative to the :ref:`theme option <theme options>` ``no_index``.
* ``stub``: Marks the page as a temporary or incomplete page that serves as a
  placeholder for future content.
* ``body-class``: Add classes to the body HTML tag, scoping the whole webpage.
  Useful for customizing the header, sidebars. Use :ref:`rst-class <theme rst-class>`
  for direct element styling.

When visiting a page with the ``stub`` metadata, the script searches for the
suggested alternative to redirect to. Useful for when the content is under
review in a pull request or different tag. The suggested alternative is the
value, for example ``:stub: pull/1234``.

.. _theme rst-class:

Direct classes
~~~~~~~~~~~~~~

Some directives like ``figure`` and ``toctree`` support setting a class with the ``class`` option; for any directive, ``rst-class`` can be used, for example:

.. code:: rst

   .. rst-class:: hero

   **Software**: The best software ever!
   =====================================

Enables a fancy landing page. Another notable mentions is setting
``:class: grid`` at the toctree to show cards for each top-level table of contents item.

.. _theme doxygen:

Doxygen theme
-------------

Minimal doxygen support is provided adding custom css and javascript on top
of `Doxygen Awesome <https://jothepro.github.io/doxygen-awesome-css/>`__.

A implementation example for both Doxygen Awesome and Doctools layer is
provided at :git+ToF:`commit/ff31b4ab02fcc04a6d51d62bf59cf66e776a7a88+`
