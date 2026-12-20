Theme options
=============

Set these options in ``html_theme_options`` in ``conf.py``. Every value is a
string, also the numbers and ``"true"`` / ``"false"``. An option that you do
not set keeps its default.

``mekki`` is built on Sphinx's ``basic`` theme, so the options of ``basic``
work too. The main ones are on this page, marked as inherited from ``basic``;
`Builtin themes <https://www.sphinx-doc.org/en/master/usage/theming.html#builtin-themes>`_
in the Sphinx documentation has the full list.

This is an example of options changed from their defaults:

.. code-block:: python
   :caption: conf.py

   html_theme_options = {
       "sidebarwidth": "280",
       "default_color_scheme": "light",
   }

Page
----

.. confval:: body_min_width
   :default: ``"0"``

   The minimum width of the body, in pixels or as a CSS length. On a narrower
   screen the page scrolls sideways. ``"0"``: the body always fits the screen.

   Inherited from ``basic``, where the default is ``"360"``.

   .. versionchanged:: 0.6.2
      The default is ``"0"``; it was ``"360"`` before.

.. confval:: body_max_width
   :default: ``"none"``

   The maximum width of the body, in pixels or as a CSS length. ``"none"``: no
   limit.

   Inherited from ``basic``, where the default is ``"800"``.

.. confval:: relbar
   :default: ``"true"``

   Show the related (navigation) bars above and below the body. They replace
   Sphinx's ``relations.html`` in the sidebar, which is removed even if
   ``html_sidebars`` has it. With ``"false"`` there are no bars, and the
   sidebar contents are used as they are.

   .. versionchanged:: 0.5.0
      The default is ``"true"``; it was ``"false"`` before.

Sidebar
-------

.. confval:: nosidebar
   :default: ``"false"``

   ``"true"``: show no sidebar, and no button for it.

   Inherited from ``basic``.

.. confval:: sidebarwidth
   :default: ``"240"``

   The width of the sidebar in pixels.

   Inherited from ``basic``, where the default is ``"230"``.

.. confval:: logo_link
   :default: ``"root"``

   Where the logo and the project title link to: ``"root"`` (the first page of
   the document), ``"top"`` (the top of the current page) or ``"none"`` (no
   link).

.. confval:: logo_dark
   :default: ``""``

   The logo of the dark color scheme: the name of a file in
   ``html_static_path``, or a URL. When it is empty, ``html_logo`` is used in
   both schemes. It is ignored without ``html_logo``. See :ref:`dark-logo`.

   .. versionadded:: 0.5.0

.. confval:: show_sidebar_title
   :default: ``"true"``

   Show the project title at the top of the sidebar.

.. confval:: show_sidebar_version
   :default: ``"false"``

   Show the version (``version`` in ``conf.py``) under the project title. An
   empty version is not shown.

   .. versionadded:: 0.2.0

.. confval:: globaltoc_collapse
   :default: ``"true"``

   Open only the section of the current page in the global table of contents.
   ``"false"``: keep every entry open on every page.

   Inherited from ``basic``.

.. confval:: globaltoc_includehidden
   :default: ``"true"``

   List the toctrees with the ``:hidden:`` option in the global table of
   contents too.

   Inherited from ``basic``, where the default is ``"false"``.

.. confval:: globaltoc_maxdepth
   :default: ``""``

   The number of levels in the global table of contents. When it is empty, the
   ``maxdepth`` of each toctree is used.

   Inherited from ``basic``.

Buttons
-------

See :ref:`buttons` for what they do.

.. confval:: sidebar_toggle
   :default: ``"true"``

   Show the button that hides and shows the sidebar.

   .. versionadded:: 0.3.0

.. confval:: color_scheme_toggle
   :default: ``"true"``

   Show the button that switches between the light and the dark colors.

   .. versionadded:: 0.3.0

.. confval:: relation_buttons
   :default: ``"true"``

   Show the buttons to the index, to the Python module index and to the
   previous and the next page. With ``"false"``, the related bars have text
   links instead.

   .. versionadded:: 0.3.0

   .. versionchanged:: 0.6.0
      Added the button to the Python module index.

.. confval:: buttons_fade_delay
   :default: ``"10"``

   After how many seconds the buttons at the top right fade out. ``""`` or
   ``"0"``: they never fade.

   .. versionadded:: 0.3.0

Keyboard
--------

These keys work while no text box has the focus. For the access keys of the
buttons, see :ref:`access-keys`.

.. confval:: navigation_with_keys
   :default: ``"false"``

   Go to the previous page with the left arrow key, and to the next page with
   the right arrow key.

   Inherited from ``basic``.

.. confval:: enable_search_shortcuts
   :default: ``"true"``

   Go to the search box in the sidebar with :kbd:`/`, and remove the
   highlighting of the words found by a search with :kbd:`Esc`.

   Inherited from ``basic``.

Colors
------

.. confval:: default_color_scheme
   :default: ``"auto"``

   The colors until the reader chooses with the button: ``"auto"`` (as the
   system prefers), ``"light"`` or ``"dark"``.

   .. versionadded:: 0.3.0

.. confval:: pygments_style_light
   :default: ``""``

   The Pygments style of code in the light scheme and in print, for example
   ``"tango"``. When it is empty, ``pygments_style`` in ``conf.py`` is used.
   See :ref:`code-colors`.

   .. versionadded:: 0.4.0

.. confval:: pygments_style_dark
   :default: ``"none"``

   The Pygments style of code in the dark scheme, for example ``"one-dark"``.
   ``"none"``: no colors.

   .. versionadded:: 0.4.0

Footer
------

.. confval:: show_footer
   :default: ``"true"``

   Show the footer. With ``"false"``, the other options of the footer and
   Sphinx's ``html_show_copyright``, ``html_last_updated_fmt`` and
   ``html_show_sphinx`` have no effect.

   .. versionadded:: 0.2.0

.. confval:: show_project
   :default: ``"false"``

   Show the project name (``project`` in ``conf.py``) at the start of the
   footer.

.. confval:: show_version
   :default: ``"false"``

   Show the version (``version`` in ``conf.py``) at the start of the footer,
   after the project name. An empty version is not shown.

Fonts
-----

See :ref:`fonts` for the fonts used by default.

.. confval:: font_family
   :default: ``""``

   The fonts of the text, as a CSS ``font-family`` list.

   .. versionadded:: 0.2.0

.. confval:: code_font_family
   :default: ``""``

   The fonts of inline code and code blocks, as a CSS ``font-family`` list.

   .. versionadded:: 0.2.0
