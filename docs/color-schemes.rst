Color schemes
=============

``mekki`` has light and dark colors. The color scheme button at the top right
of the window goes through three choices. It shows the icon of the current one
and names it in its tooltip:

auto
   Light or dark, as the system (the OS or the browser) prefers.

light
   Always light.

dark
   Always dark.

From auto it first goes to the scheme that is not the system's, so the first
click always changes the colors. The choice is kept in the browser and applies
to every page of the site. Pages are always printed in the light colors.

Default color scheme
--------------------

Until the reader chooses, :confval:`default_color_scheme` decides. It also
works without the button and without scripts. To keep the light colors only,
hide the button and set the default:

.. code-block:: python
   :caption: conf.py

   html_theme_options = {
       "color_scheme_toggle": "false",
       "default_color_scheme": "light",
   }

.. _dark-logo:

Logo
----

A logo made for a white background can be hard to see on the dark one.
:confval:`logo_dark` gives the dark scheme its own logo in place of
``html_logo``:

.. code-block:: python
   :caption: conf.py

   html_logo = "_static/logo.png"
   html_static_path = ["_static"]
   html_theme_options = {"logo_dark": "logo-dark.png"}  # _static/logo-dark.png

The logo changes with the button too. Pages are printed with ``html_logo``.

.. _code-colors:

Code
----

Code blocks have no syntax coloring by default. Two options give each scheme
its own `Pygments style <https://pygments.org/styles/>`_; these pages use the
following ones:

.. code-block:: python
   :caption: conf.py

   html_theme_options = {
       "pygments_style_light": "tango",
       "pygments_style_dark": "one-dark",
   }

- :confval:`pygments_style_light` is also used in print. When it is empty, the
  light scheme uses ``pygments_style`` in ``conf.py``.
- :confval:`pygments_style_dark` is ``"none"`` by default, so the colors of a
  light style are never left on the dark background.

Only the colors of the text come from the styles. The backgrounds of code
blocks and of highlighted lines keep the colors of ``mekki``.

.. note::

   Sphinx's own dark Pygments style (``pygments_style = { dark = ... }`` in
   the ``theme.toml`` of a theme) is not used. It follows only the
   preference of the system, not the button.

Change the colors
-----------------

The colors are CSS variables, so a CSS file of your project can change them
(see :ref:`custom-css` for how to add one). Set a variable for each scheme:

.. code-block:: css
   :caption: _static/custom.css

   /* light */
   :root {
       --mkc-doc-anchor: #00695c;
       --mkc-doc-anchor-visited: #00695c;
   }

   /* dark, chosen with the button */
   html[data-color-scheme="dark"] {
       --mkc-doc-anchor: #80cbc4;
       --mkc-doc-anchor-visited: #80cbc4;
   }

   /* dark, as the system prefers */
   @media (prefers-color-scheme: dark) {
       html[data-color-scheme="auto"],
       html:not([data-color-scheme]) {
           --mkc-doc-anchor: #80cbc4;
           --mkc-doc-anchor-visited: #80cbc4;
       }
   }

Some of the variables:

.. list-table::
   :header-rows: 1
   :widths: 45 55

   * - Variable
     - Color of
   * - ``--mkc-doc-bg``, ``--mkc-doc-fg``
     - the background and the text of the body
   * - ``--mkc-doc-anchor``, ``--mkc-doc-anchor-visited``, ``--mkc-doc-anchor-hover``
     - links in the body
   * - ``--mkc-doc-code-bg``, ``--mkc-doc-code-fg``
     - inline code
   * - ``--mkc-doc-cblk-bg``
     - the background of code blocks
   * - ``--mkc-doc-cblk-hll-bg``
     - the background of highlighted lines in code blocks
   * - ``--mkc-sb-bg``, ``--mkc-sb-fg``, ``--mkc-sb-anchor``
     - the background, the text and the links of the sidebar
   * - ``--mkc-rb-bg``, ``--mkc-rb-fg``, ``--mkc-rb-border``
     - the related bars

All of them are at the start of ``mekki.css``.
