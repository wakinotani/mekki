========================================================================
mekki
========================================================================

A simple, lightweight `Sphinx <https://www.sphinx-doc.org>`_ HTML theme.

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
  the global table of contents, "Show Source" and the search box. It is
  hidden on screens narrower than 900px and when printing.
- Buttons at the top right of the window, from left to right: hide and show
  the sidebar (``sidebar_toggle`` option), switch between the light and the
  dark colors (``color_scheme_toggle`` option, see Color schemes), go to the
  general index, to the Python module index (only in a project that documents
  Python modules), to the previous and to the next page (``relation_buttons``
  option; an empty space where there is no previous or next page, so the
  others stay in place; no index button with ``html_use_index = False``;
  with Sphinx's accesskeys I, P and N, for example Alt+P / Alt+N in Chrome
  on Windows, Control+Option+P / N on macOS). Each
  tooltip says what the button does. A hidden sidebar stays hidden on the
  next pages until the browser tab is closed (the state is kept in
  ``sessionStorage``). On screens narrower than 900px the sidebar toggle
  shows the sidebar over the body; clicking a link in it or anywhere outside
  it closes it again.
- The body takes the rest of the width, and the footer is placed at the
  bottom of the body column. The ``show_footer`` option hides it.
- The related (navigation) bars are shown above and below the body, inside
  the body column. ``relbar = "false"`` hides them.
- Code blocks have no syntax coloring by default (Sphinx's ``"none"``
  Pygments style, as in ``basic``). Set ``pygments_style`` in ``conf.py``
  to color them, for example ``pygments_style = "tango"``.

Theme options
========================================================================

Besides the options inherited from the ``basic`` theme, ``mekki`` sets these
defaults:

.. code-block:: python

   html_theme_options = {
       "nosidebar": "false",      # hide the sidebar if "true"
       "sidebarwidth": "240",     # sidebar width in pixels
       "body_max_width": "none",  # maximum body width ("none": no limit)
       "relbar": "true",          # hide the related bars if "false"
       "sidebar_toggle": "true",  # hide the sidebar toggle button if "false"
       "color_scheme_toggle": "true",  # hide the color scheme toggle button if "false"
       "default_color_scheme": "auto",  # "auto" (as the system), "light" or "dark"
       "pygments_style_light": "",  # Pygments style of code in the light scheme ("": pygments_style)
       "pygments_style_dark": "none",  # Pygments style of code in the dark scheme ("none": no colors)
       "relation_buttons": "true",  # hide the index and previous/next page buttons if "false"
       "buttons_fade_delay": "10",  # fade out the buttons at the top right after so many seconds
       "show_footer": "true",     # hide the footer if "false"
       "show_project": "false",   # show the project name in the footer if "true"
       "show_version": "false",   # show the version in the footer if "true"
       "logo_link": "root",       # where the logo and the title link to
       "logo_dark": "",           # logo of the dark scheme in html_static_path ("": html_logo)
       "show_sidebar_title": "true",  # hide the project title in the sidebar if "false"
       "show_sidebar_version": "false",  # show the version under the project title if "true"
       "globaltoc_collapse": "true",  # keep every entry of the sidebar toc open if "false"
       "globaltoc_includehidden": "true",  # leave out toctrees with :hidden: if "false"
       "font_family": "",         # fonts of the text ("": the default)
       "code_font_family": "",    # fonts of the code ("": the default)
   }

The sidebar contents can be changed with ``html_sidebars`` in ``conf.py``.
The default is:

.. code-block:: python

   html_sidebars = {
       "**": ["globaltoc.html", "sourcelink.html", "searchbox.html"],
   }

The previous/next links of Sphinx's ``relations.html`` are not in the
default: the previous/next page buttons at the top right do that. To have
them in the sidebar as well, for example with ``relation_buttons =
"false"``, add ``"relations.html"`` to ``html_sidebars``.

``globaltoc.html`` is mekki's own version of Sphinx's ``globaltoc.html``,
which it replaces. It follows the ``basic`` options ``globaltoc_collapse``,
``globaltoc_includehidden`` and ``globaltoc_maxdepth``. By default only the
section of the current page is opened; ``globaltoc_collapse = "false"`` keeps
every entry open on every page. Toctrees with ``:hidden:`` are listed unless
``globaltoc_includehidden`` is ``"false"``.

When ``relbar`` is ``"true"``, ``relations.html`` is removed from the sidebar
contents, including one given in ``html_sidebars``. When it is ``"false"``,
the sidebar contents are used as they are.

``sidebar_toggle = "false"`` leaves out the sidebar toggle button and its
script. There is no button when there is no sidebar (``nosidebar``). The
button and its script are part of the page itself, so with ``sphinx-mekki``
they work in the single HTML file as well. A project that overrides the
``extrahead`` block in its ``_templates/layout.html`` should call
``{{ super() }}`` in it: the script that hides the sidebar before the page is
drawn is there.

With the related bars (``relbar = "true"``, the default), the same buttons are also at
the right end of the top and the bottom bar; those of the top bar are right
under the fixed ones while the page is at the top. They are in the text
color of the bars, a little lighter until hovered; they do not fade and
scroll with the bars, and the links of the bars stay to the left of them.
The index, the module index and the previous/next page buttons replace the
"index", "modules", "previous" and "next" text links of the bars (with
``relation_buttons = "false"`` the text links stay).

``buttons_fade_delay`` fades out the buttons at the top right so many
seconds after a page is loaded, 10 by default (not the ones in the related
bars). A faint trace of them stays, and clicks go through it to the page
under them, so that a quick click on a link there does not hit a button.
They come back when the mouse rests on them for a moment (0.3 seconds) or
one of them has the keyboard focus, and fade out again 3 seconds after the
mouse leaves them. They fade only where a mouse can hover; on
touch screens they always stay. ``""`` or ``"0"``: they never fade. This
needs scripts.

``show_footer = "false"`` hides the footer: no ``div.footer`` is rendered,
so no empty space is left under the body, and ``show_project``,
``show_version`` and Sphinx's ``html_show_copyright``,
``html_last_updated_fmt`` and ``html_show_sphinx`` have no effect.

``show_project`` and ``show_version`` add the project name and the version
(``project`` and ``version`` in ``conf.py``) at the start of the footer, as
"project version", "project" or "version". An empty ``version`` is not
shown. The rest of the footer is controlled by Sphinx's
``html_show_copyright``, ``html_last_updated_fmt`` and ``html_show_sphinx``.
Unlike ``basic``, which shows "© Copyright ." then, no copyright is shown
when ``copyright`` is not set in ``conf.py``.

``logo_link`` says where the logo and the project title at the top of the
sidebar link to: ``"root"`` (the root document), ``"top"`` (the top of the
current page) or ``"none"`` (no link). The logo is shown when ``html_logo``
is set, and the project title unless ``show_sidebar_title`` is ``"false"``;
with neither of them, the sidebar starts with the table of contents.
``show_sidebar_version = "true"`` adds the version (``version`` in
``conf.py``) under the project title; an empty ``version`` is not shown.

``logo_dark`` gives another logo to the dark color scheme, in place of
``html_logo``: the name of a file in ``html_static_path``, or a URL. It is
ignored without ``html_logo``, and pages are printed with ``html_logo``.

.. code-block:: python

   html_logo = "_static/logo.png"
   html_static_path = ["_static"]
   html_theme_options = {"logo_dark": "logo-dark.png"}  # _static/logo-dark.png

Both logos are in the page and the CSS shows the one of the current scheme,
so the logo changes with the color scheme toggle too. ``sphinx-mekki``
embeds both of them (it needs a version that supports ``logo_dark``).

Color schemes
========================================================================

``mekki`` has light and dark colors. The button at the top right of the
window (right of the sidebar toggle) goes through three choices, showing
the icon of the current one and telling it in its tooltip:

- auto: light or dark, as the system (the OS or the browser) prefers
- light
- dark

From auto it first goes to the scheme that is not the system's, so the first
click always changes the colors. The choice is kept in the browser
(``localStorage``) and applies to every page of the site; with a single HTML
file of ``sphinx-mekki`` opened from the disk, browsers may share it between
all such files. Pages are always printed in the light colors.

Until the reader chooses, ``default_color_scheme`` decides: ``"auto"`` (the
default), ``"light"`` or ``"dark"``. It also works without the button
(``color_scheme_toggle = "false"``) and without scripts. To keep the light
colors only, set both:

.. code-block:: python

   html_theme_options = {
       "color_scheme_toggle": "false",
       "default_color_scheme": "light",
   }

The colors are CSS variables (``--mkc-...``); the dark ones are set on
``html[data-color-scheme="dark"]`` (and, for auto, in
``@media (prefers-color-scheme: dark)``), so a project CSS can change them
there.

Code blocks have no syntax coloring by default. The theme options
``pygments_style_light`` and ``pygments_style_dark`` give a Pygments style
to each scheme, for example:

.. code-block:: python

   html_theme_options = {
       "pygments_style_light": "tango",
       "pygments_style_dark": "one-dark",
   }

``"none"`` leaves the code plain. ``pygments_style_light`` is also used in
print; with ``""`` (its default) the light scheme uses ``pygments_style``
in ``conf.py`` instead (none by default). ``pygments_style_dark`` is
``"none"`` by default, so the colors of the light scheme are never left on
the dark background. The backgrounds of code blocks and of highlighted lines
keep the colors of ``mekki`` in both schemes.

Sphinx's own dark Pygments style (``pygments_style = { dark = ... }`` in a
theme's ``theme.toml``) is not used: it follows only the system's
preference, not the color scheme toggle.

Fonts
========================================================================

``mekki`` uses no web fonts, so a page needs no other file. By default:

- the text is shown in the browser's ``sans-serif`` font
- the code (inline code and code blocks) is shown in the monospace font of
  each OS: SF Mono (Safari on macOS and iOS), Menlo (other browsers on
  macOS), Consolas (Windows), Liberation Mono or DejaVu Sans Mono (Linux),
  or the default monospace font (Android)

No Chinese, Japanese or Korean font is named. Such text is shown in the font
the browser picks for the language of the page, which is Sphinx's
``language`` (``<html lang="...">``), so set ``language`` to the language of
your text, for example ``language = "ja"``.

A monospace font looks larger than the text at the same size, and each OS
uses another one, so code blocks are scaled with the CSS
``font-size-adjust: 0.5``: their lowercase letters are half the font size
high, whatever the font. Browsers without it (Chrome and Edge before 127,
Safari before 17) show code blocks at the text size.

To use other fonts, set ``font_family`` and ``code_font_family`` to a CSS
``font-family`` list, which replaces the default:

.. code-block:: python

   html_theme_options = {
       "font_family": '"Noto Sans", "Noto Sans CJK JP", sans-serif',
       "code_font_family": '"Source Code Pro", "Noto Sans Mono CJK JP", monospace',
   }

The same can be done with a CSS file of your project, which is loaded after
``mekki.css`` and overrides the variables ``--mkf-sans-serif`` (text) and
``--mkf-monospace`` (code):

.. code-block:: python

   # conf.py
   html_static_path = ["_static"]
   html_css_files = ["custom.css"]

.. code-block:: css

   /* _static/custom.css */
   :root {
       --mkf-sans-serif: "Noto Sans", "Noto Sans CJK JP", sans-serif;
       --mkf-monospace: "Source Code Pro", "Noto Sans Mono CJK JP", monospace;
   }

With ``sphinx-mekki``, this CSS is embedded in the page as well. A font named
in either way is only used where it is installed; end the list with
``sans-serif`` or ``monospace`` for the others.

Footer
========================================================================

The footer is shown unless ``show_footer`` is ``"false"`` (see Theme
options). It is split into these blocks, in this order:

- ``footer_project``: the project name and version (``show_project`` /
  ``show_version``)
- ``footer_copyright``: "© Copyright ..." (``html_show_copyright``; nothing
  without ``copyright``)
- ``footer_last_updated``: "Last updated on ..." (``html_last_updated_fmt``)
- ``footer_sphinx``: "Created using Sphinx ..." (``html_show_sphinx``)

To change some parts, add a ``_templates/layout.html`` to your project
(with ``templates_path = ["_templates"]`` in ``conf.py``) that overrides
only those blocks, for example:

.. code-block:: jinja

   {% extends "!layout.html" %}
   {% block footer_copyright %}&#169; 2026 Your Name{% endblock %}
   {% block footer_project %}{{ project }} v{{ version }}{% endblock %}

An overridden block is shown as it is: for example, ``footer_project`` above
is shown even if ``show_project`` and ``show_version`` are ``"false"``.

Enjoy writing docs!
