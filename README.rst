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

Theme options
========================================================================

.. code-block:: python

   html_theme_options = {
       "nosidebar": "false",   # hide the sidebar if "true"
       "sidebarwidth": "240",  # sidebar width in pixels
   }

Enjoy writing docs!
