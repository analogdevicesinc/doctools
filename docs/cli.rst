.. description::

   "Serve" launches a live doc server, "custom doc" generates a custom html or
   pdf, with only the content that matters, and "aggregate" builds all docs at
   once.

.. _cli:

Command line interface
======================

The Doctools bundles a command line interface called ``adoc`` meant to ease both
continuous integration and local builds of the documentation.

Below, each command is briefly described, and it is worth noting that every
command supports the ``--help`` option for quick lookup.

See :ref:`mcp` to learn how to integrate with your favorite AI coding harness.

.. _serve:

Serve
-----

Watches the docs and source code to rebuild it on edit.
Similar to ``mkdocs serve``, ``webpack serve``, ``npm run start``, ``hugo server``,
and so on.

The webpage pools timestamp changes and commands on the ``.dev-pool`` file.

To launch a watched instance, do:

.. shell::

   $cd /path/to/docs
   $adoc serve

Where ``/path/to/docs`` is the path to the folder containing the Sphinx ``Makefile``.

To also watch changes made to theme itself, use the ``--dev`` option, just make
sure to have Doctools as :ref:`development-install`.

For PDF output, do:

.. shell::

   /path/to/docs
   $adoc serve --builder pdf

Make sure to use an PDF viewer that watches the file timestamp
and automatically reloads, such as Gnome PDF (Evince).

.. tip::

   The PDF's table of contents depth is set by the top index page's
   ``maxdepth`` property of the toctree.

All options can be listed with:

.. shell::

   $ adoc serve --help

With the optional ``adi-doctools['gui']`` installed, use ``--gui`` to launch a
full web editor see :ref:`gui-support`.

To how to integrate with your IDE, please see :ref:`vscode-support` and
:ref:`nvim-support`.

.. _serve sparse:

Sparse builds
+++++++++++++

Inspired on git sparse clones, it is possible to build only some parts of the
documentation, for example:

.. shell::

   # Include only learning/**/* and solutions/**/*
   $ adoc serve --sparse learning solutions

This is a critical feature to build large docs, ensuring snappy live reloads.

How does it even work?
~~~~~~~~~~~~~~~~~~~~~~

It sets up multiple Sphinx configurations:

* ``interref_repos: [..., <repo>]``: Add current repository to ``intersphinx``
  cross-references.
* ``intersphinx_disabled_reftypes: ['']``: Resolve any local reference as
  cross-reference, if not found locally.
* ``exclude_patterns: [...]``: Exclude all files masked by ``--sparse``, using
  known patterns.
* ``suppress_warnings: [..., 'toc.excluded', 'toc.empty_glob']``: Suppress some
  toctree warnings caused by the mask.

The result is: the exclude list excludes files from being read, and if the
built pages have local references and they are not found, they are linked to
the remote inventory *./objects.inv*, finally, the suppress warning list drops
the warnings related to the excluded files in the table of contents.

.. _serve lfs:

Git LFS integration
+++++++++++++++++++

Serve detects if a repository uses `Git Large File Storage <https://git-lfs.com>`__
to fetch (smudge) the watched binaries on demand.

This enables users to clone a repo with ``git lfs install --skip-smudge``
and only fetch, on demand, the binary resources they are working on,
significantly reducing clone time and bandwidth usage.

.. caution::

   ``GIT_LFS_SKIP_SMUDGE=1`` and ``--skip-smudge`` are not identical!

   .. shell::
      :no-path:

      # Still fetches with either set.
      $git lfs pull -I pointer_file
      # Only fetches with --skip-smudge, skipped with GIT_LFS_SKIP_SMUDGE=1
      $git lfs smudge < pointer_file > /tmp/file.png

The per-file fetch is triggered by a GET request, such as when opening the
local server page in a browser, or by touching the watched source file.

The HTML GET request triggers a fetch for all Git LFS rules on the
*.gitattributes* file, while a "touch" only works on file types that are
also watched by the server.

If neither the GET request nor the touch file to fetch is suitable,
it is possible to pull the file directly with:

.. code-block:: bash

   git lfs pull public -I file_basename

Be mindful of the ``file_basename``, e.g. *my_image.jpg*,
full paths like *path/to/my_image.jpg* will silently fail.

How can I rebuild the whole documentation within Serve?
+++++++++++++++++++++++++++++++++++++++++++++++++++++++

Run ``make clean`` in another tab, it will trigger a full rebuild.

Do **not** do ``make clean html`` since it will generate a build without the
proper Serve environment and live reload won't work properly.

Why is the output missing styling (CSS stylesheet)?
+++++++++++++++++++++++++++++++++++++++++++++++++++

You probably did a :ref:`development-install` without :ref:`web-compiler`
and you are building directly (``make html``) instead of using Serve.

If you don't want to install ``npm``, use Serve and accept the prompt to
fetch the pre-built web-scripts from the latest release.

Why is the Python source code of this repo not watched?
+++++++++++++++++++++++++++++++++++++++++++++++++++++++

Since a Python scripts change would affect rebuilding the whole documentation,
those files are not watched by design even with the ``--dev`` option.
Extensions at the doc itself are, however.

Alternatively, touch the source doc of the open page to rebuild only it
with the edited Python code.

.. _author-mode:

Why was Author Mode renamed to Serve?
+++++++++++++++++++++++++++++++++++++

Solely to match other tools like ``mkdocs serve``, ``webpack serve``,
``npm run start``, ``hugo server``.

.. _search-docs:

Search docs
-----------

Search Sphinx documentation using each site's ``searchindex.js`` and
``objects.inv``. By default, the command searches all documentation repositories,
excluding the ADI Open Source landing page.

For example:

.. shell::

   $ adoc search --repo system-level --limit 1 AD9084
    [0] AD9084
    https://analogdevicesinc.github.io/system-level/software/iio-oscilloscope/ad9084/
    :external+system-level:ref:`ad9084 iio-oscilloscope` ...
      AD9084 Capture Window Main receivers are handled by the axi-ad9081-rx-hpc
      IIO device, The number of channels depend on the JESD mode (M) p...

More examples:

.. shell::

   $ adoc search --repo system-level -- user guide
   $ adoc search --repo system-level,hdl,no-OS -- axi
   $ adoc search --url https://analogdevicesinc.github.io/hdl/2023_R2 -- ad4630
   $ adoc search --repo hdl --limit 10 -- axi

Fetch source
++++++++++++

For a search, you can chain the ``adoc search --fetch`` command, for example:

.. shell::

   $ adoc search --fetch 1
     Format: Markdown
     Document: system-level/solutions/reference-designs/ad4062-ardz/index

     --------------------------------------------------------------------
     ![](https://media.githubusercontent.com/media/.../eval-angle.png)

     # EVAL-AD4060/AD4062-ARD

     Compact, Low Power, 12-Bit/16-Bit, 2 MSPS Easy Drive SAR ADCs.

     ![](https://media.githubusercontent.com/.../ad4062-ardz/eval-angle.png)

By default it outputs in markdown, use ``--format src`` for the original source, or
``html`` for html, for example:

.. shell::

   $ adoc search --fetch 1 --format src
     Format: Source (reST)
     Document: system-level/solutions/reference-designs/ad4062-ardz/index

   --------------------------------------------------------------------
   .. collection:: EVAL-AD4060/AD4062-ARDZ
      :subtitle: Evaluating the AD4060/AD4062 Compact, Low Power, ...
      :image: eval-angle.png
      :label: eval user-guide

Search dokuwiki
+++++++++++++++

As a transition tool, it is also possible to search the DokuWiki
(https://wiki.analog.com):

.. shell::

   $ adoc search-wiki ad9084 profile

Usage is identical, but the fetch output is either DokuWiki markup or html.

.. _custom-doc:

Custom Doc
----------

Generates custom documents with filtered content from all documentations of the
watched repositories (see :git-doctools:`adi_doctools/lut.py`).

For PDF output, LaTeX is used, please read :ref:`latex` to how to setup.

To quick start, run the tool twice in an empty directory.

.. shell::

   $cd /tmp/my_doc
   $adoc custom-doc
    Configuration file doc.yml not found, created template at:
    /tmp/my_doc/doc.yml
    Update it with the desired sources and rerun the tool.
   $adoc custom-doc --builder pdf
    [ build output ]

The *doc.yml* file is a concise human-readable markup file to set the desired
content and some other options.
Running the tool in a directory without the *doc.yml* will instantiate a template
and return.
If the necessary repositories are not found, the tool will clone for you.

In general, you can first clone and checkout your current work and then run the tool,
to build the doc with your own changes.

Some documentations depend on auto generated sections and extra features, use
the ``--extra`` option to enable those; it considers that the environment has all
the tools needed, for example, ``vivado`` is accessible for the HDL documentation.
See :git-doctools:`adi_doctools/cli/custom_doc.py` to understand how the extra steps are
included, but in summary, they are just a sequence of bash commands wrapped on python.

For all options, do:

.. shell::

   $adoc custom-doc --help

Here is a minimal *doc.yml*:

.. code-block:: yaml

   project: Custom user guide
   description: Subtitle of the user guide

   include:
     - documentation/software/libiio/cli.rst

   custom:
     - custom-pages/index.rst

   entry-point:
     - caption: My custom index
       files:
         - custom-pages/index.rst

   config:
       documentation:
         branch: "my-branch"

   extensions:
      - sphinx.ext.duration

The ``include`` option contains the list of files to include in the custom
document, with the first level of the path the label (normally the repository
name).

During generation, the tool will resolve the hierarchy of the included docs,
adding pages until the repository top-level page is reached.
This may result in unwanted content being added and empty "category" sections.

To resolve that, it is possible to create custom top-level toctrees with the
``entry-point`` option.
In summary, this:

.. code:: yaml

   entry-point:
     - caption: HDL design
       files:
         - some/custom/intro.rst
         - hdl/some/project.rst

Resolves at *index.rst* into:

.. code:: reST

   .. toctree::
      :caption: HDL design

      some/custom/intro
      hdl/some/project

Additional configuration can be added to the ``config`` option:

* ``repository``: Sets the repository to clone, if unset, is inferred as the
  label name. Useful when using the same repository multiple times for
  different branches.
* ``branch``: Clone the repository from a specific branch, overwrite "main".
  If the repository is already present, this option has no effect.
* ``extra``: Do steps that require extra software, for example, some vendor SDK.

The option ``extensions`` allow appending extra Sphinx extensions, beyond the
automatically imported from the sourced documentations.

Generate the doc.yml from a collection
++++++++++++++++++++++++++++++++++++++

A :ref:`collection <directive collection>` directive describes which pages of
which repositories belong together, and can be used to generate the *doc.yml*:

.. shell::

   $ cd /tmp/my_doc
   $ adoc custom-doc ~/documentation/docs/solutions/reference-designs/ad4052-ardz/index.rst
     Generated doc.yml at /tmp/my_doc/doc.yml from ~/documentation/docs/solutions/reference-designs/ad4052-ardz/index.rst
     [ build output ]

The page can also be an url:

.. shell::

   $ adoc custom-doc https://analogdevicesinc.github.io/documentation/solutions/reference-designs/ad4052-ardz/index.html

Just like :ref:`serve`, Custom doc also has :ref:`serve lfs`.
The current limitation is that only copied images (from the sphinx's "copying images..."
step) are looked for lfs pointers, so artifacts from other steps are missed, such as
from the download directive.

Working with multiple docs
++++++++++++++++++++++++++

Suppose you edited and tested multiple docs together, it could be helpful
to try a local inventory file first, to check references before publication.

Having this in mind, if you build the edited documentation first, and then execute
``custom-doc``, it will consider the local inventory *objects.inv* also.

Here is a example of auto-resolved *intersphinx_mapping* by ``custom-doc``, at the
*_build/conf.py*:

.. code:: py

   # -- External docs configuration ----------------------------------------------

   intersphinx_mapping = {
       # Docs locally edited and referenced
       'hdl':
           ('https://analogdevicesinc.github.io/hdl',
            ('/path/to/my_project/hdl/docs/_build/html/objects.inv', None)),
       'documentation':
           ('https://analogdevicesinc.github.io/documentation',
            ('/path/to/my_project/documentation/docs/_build/html/objects.inv', None)),
       # Doc not locally edited, but referenced
       'scopy':
           ('https://analogdevicesinc.github.io/scopy', None),
   }

Learn more about the core of this behavior at
:external+sphinx:mod:`sphinx.ext.intersphinx`'s ``intersphinx_mapping``.

For a single doc, without ``custom-doc``, there is also ``interref_local`` described
at :ref:`in-org-ref`.

Aggregate
---------

.. tip::

   This feature is useful to batch build/test all tracked documentations.

Generates all documentations of the watched repositories
(see :git-doctools:`adi_doctools/lut.py`).

Two generation strategies are available:

* monolithic: patches all docs together into a single monolithic output (default).
* symbolic: generate each doc independently, just save them together (``--symbolic``).

For the monolithic output, do:

.. shell::

   /tmp/all-docs
   $adoc aggregate

Some documentations depend on auto generated sections and extra features, use
the ``--extra`` option to enable those; it considers that the environment has all
the tools needed, for example, ``vivado`` is accessible for the HDL documentation.
See :git-doctools:`adi_doctools/cli/aggregate.py` to understand how the extra steps are
included, but in summary, they are just a sequence of bash commands wrapped on python.

For all options, do:

.. shell::

   $adoc aggregate --help

.. _miscellaneous:

Miscellaneous
-------------

Some extra tools are provided to fix compatibility issues and support legacy
methodologies.

.. _miscellaneous zensical-to-latexpdf:

MkDocs/Zensical output to LaTeX PDF
+++++++++++++++++++++++++++++++++++

The beloved PDF theme can also be used with `Zensical <https://zensical.org/>`__
by executing a miscellaneous transform to latex first.

.. shell::

   # mkdocs or zensical
   $ zensical build -f mkdocs.yml
   $ adoc misc zensical-to-latex
   # podman or docker
   $ podman pull docker.cloudsmith.io/adi/containers/adi/doctools-latex:v1
   # Build pdf inside the container
   $ podman run --rm -v "$PWD/_build/latex:/work" -w /work adi/doctools-latex:latest make

.. _miscellaneous zensical-to-myst:

MkDocs/Zensical to Sphinx+MyST converter
++++++++++++++++++++++++++++++++++++++++

Sphinx is a documentation builder created in 2008 and used by the Linux Kernel,
Python, Matplotlib, PyTorch, Blender, among others.

To migrate to it, Doctools provides ``zensical-to-myst`` utility:

.. shell::

   # Migrate
   $ adoc misc zensical-to-myst --config-file mkdocs.yml
   # Check build
   $ adoc serve -d ./docs
   # Clean-up and commit
   $ git rm mkdocs.yml
   $ git add .
   $ git commit -sm "feat(docs): migrate to sphinx"

It does minor transforms to convert the Markdown flavor from MkDocs flavor to
MyST flavor. A minimal ``conf.py`` is added if missing. From the mkdocs YAML,
``nav`` entries are placed as toctrees, and pages outside the nav receive the
``orphan`` marker. mkdocstrings blocks become autodoc directives, and
arithmatex math is kept with MyST ``dollarmath``. The glossary becomes a Sphinx
glossary, and the first occurrence of each term per page is wrapped in a
``term`` role.
