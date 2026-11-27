========================================================================
mekki
========================================================================

A simple `Sphinx <https://www.sphinx-doc.org>`_ HTML theme that generates HTML files with minimal dependency on other pages.

It works well together with `sphinx-mekki <https://github.com/wakinotani/sphinx-mekki>`_, a Sphinx extension to embed images, download files, CSSs, and JSs into a single HTML file.

Installation
========================================================================

You are able to install ``mekki`` with ``pip``.

.. code-block:: shell

   pip install mekki

Usage
========================================================================

Set ``html_theme`` to ``mekki`` in your ``conf.py``. No entry in ``extensions`` is needed.

.. code-block:: python

   html_theme = "mekki"

Layout
========================================================================

``mekki`` is built on Sphinx's ``basic`` theme and keeps its templates, so
pages get basic's search, index and accessibility markup.

- The sidebar is on the left, takes the full height of the window and
  scrolls separately from the body. It holds the logo and project title,
  the global table of contents, the previous/next links, "Show Source" and
  the search box. It is hidden on screens narrower than 900px and when
  printing.
- The body takes the rest of the width, and the footer is placed at the
  bottom of the body column.
- By default there are no related (navigation) bars at the top and bottom
  of the page. With the ``relbar`` option they are shown above and below the
  body, inside the body column, and the previous/next links are removed from
  the sidebar.

Theme options
========================================================================

Besides the options inherited from the ``basic`` theme, ``mekki`` sets these
defaults:

.. code-block:: python

   html_theme_options = {
       "nosidebar": "false",      # hide the sidebar if "true"
       "sidebarwidth": "240",     # sidebar width in pixels
       "body_max_width": "none",  # maximum body width ("none": no limit)
       "relbar": "false",         # show the related bars if "true"
   }

The sidebar contents can be changed with ``html_sidebars`` in ``conf.py``.
When ``relbar`` is ``"true"``, ``relations.html`` is removed from the sidebar
contents, including one given in ``html_sidebars``. When it is ``"false"``,
the sidebar contents are used as they are.

Enjoy writing docs!
