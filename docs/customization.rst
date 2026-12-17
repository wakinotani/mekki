Customization
=============

.. _sidebar-header:

Logo and title
--------------

The top of the sidebar shows, from top to bottom:

- the logo, when ``html_logo`` is set in ``conf.py``
- the project title, unless :confval:`show_sidebar_title` is ``"false"``
- the version, when :confval:`show_sidebar_version` is ``"true"``

The logo and the title link to the first page of the document.
:confval:`logo_link` changes that. For a different logo in the dark scheme,
see :ref:`dark-logo`.

.. _sidebar-contents:

Sidebar contents
----------------

The rest of the sidebar is set with ``html_sidebars`` in ``conf.py``. The
default is:

.. code-block:: python
   :caption: conf.py

   html_sidebars = {
       "**": ["globaltoc.html", "sourcelink.html", "searchbox.html"],
   }

``globaltoc.html`` is ``mekki``'s own version of Sphinx's template of that
name. By default it opens only the section of the current page. To keep every
entry open on every page:

.. code-block:: python
   :caption: conf.py

   html_theme_options = {"globaltoc_collapse": "false"}

See also :confval:`globaltoc_includehidden` and :confval:`globaltoc_maxdepth`.

Sphinx's ``relations.html``, the links to the previous and the next page, is
not in the default because the buttons and the related bars do that. To have
it in the sidebar, hide the related bars and add it:

.. code-block:: python
   :caption: conf.py

   html_theme_options = {"relbar": "false"}
   html_sidebars = {
       "**": ["globaltoc.html", "relations.html", "searchbox.html"],
   }

.. _footer:

Footer
------

The footer is split into these blocks, in this order:

.. list-table::
   :header-rows: 1
   :widths: 30 35 35

   * - Block
     - Contents
     - Set with
   * - ``footer_project``
     - The project name and the version
     - :confval:`show_project`, :confval:`show_version`
   * - ``footer_copyright``
     - "© Copyright ..."
     - ``copyright``, ``html_show_copyright``
   * - ``footer_last_updated``
     - "Last updated on ..."
     - ``html_last_updated_fmt``
   * - ``footer_sphinx``
     - "Created using Sphinx ..."
     - ``html_show_sphinx``

No copyright is shown when ``copyright`` is not set in ``conf.py``.
``show_footer = "false"`` hides the whole footer.

To write a part yourself, add ``_templates/layout.html`` to your project and
override only its block:

.. code-block:: jinja
   :caption: _templates/layout.html

   {% extends "!layout.html" %}
   {% block footer_copyright %}&#169; 2026 Your Name{% endblock %}
   {% block footer_project %}{{ project }} v{{ version }}{% endblock %}

.. code-block:: python
   :caption: conf.py

   templates_path = ["_templates"]

An overridden block is shown as it is: ``footer_project`` above is shown even
when ``show_project`` and ``show_version`` are ``"false"``.

.. important::

   If you override the ``extrahead`` block, call ``{{ super() }}`` in it. The
   script that sets the color scheme and hides the sidebar before the page is
   drawn is there.

.. _fonts:

Fonts
-----

``mekki`` uses no web fonts. By default:

- The text is in the ``sans-serif`` font of the browser.
- Code is in the monospace font of each system: SF Mono or Menlo (macOS and
  iOS), Consolas (Windows), Liberation Mono or DejaVu Sans Mono (Linux), or
  the default monospace font (Android).

To use other fonts, set a CSS ``font-family`` list. It replaces the default:

.. code-block:: python
   :caption: conf.py

   html_theme_options = {
       "font_family": '"Noto Sans", "Noto Sans CJK JP", sans-serif',
       "code_font_family": '"Source Code Pro", "Noto Sans Mono CJK JP", monospace',
   }

A font is used only where it is installed, so end the list with
``sans-serif`` or ``monospace`` for the others.

CJK fonts
~~~~~~~~~

The defaults name no Chinese, Japanese or Korean font. Such text is shown in
the font that the browser picks for the language of the page, so set
``language`` in ``conf.py`` to the language of your text:

.. code-block:: python
   :caption: conf.py

   language = "ja"

Size of code
~~~~~~~~~~~~

A monospace font looks larger than the text at the same size. Code blocks are
therefore scaled with the CSS ``font-size-adjust: 0.5``, which makes their
lowercase letters half the font size high, whatever the font. Browsers without
it (Chrome and Edge before 127, Safari before 17) show code blocks at the size
of the text.

.. _custom-css:

Your own CSS
------------

A CSS file of your project is loaded after ``mekki.css``, so it can override
anything in it:

.. code-block:: python
   :caption: conf.py

   html_static_path = ["_static"]
   html_css_files = ["custom.css"]

The fonts are CSS variables too, ``--mkf-sans-serif`` for the text and
``--mkf-monospace`` for code:

.. code-block:: css
   :caption: _static/custom.css

   :root {
       --mkf-sans-serif: "Noto Sans", sans-serif;
       --mkf-monospace: "Source Code Pro", monospace;
   }

For the colors, see :doc:`color-schemes`.
