Layout
======

``mekki`` is built on Sphinx's ``basic`` theme and keeps its templates. A page
has a sidebar on the left and the body on the right, with a related bar above
and below the body, and the footer at the bottom.

Sidebar
-------

The sidebar takes the full height of the window and scrolls separately from
the body. It holds the logo and the project title, the global table of
contents, "Show Source" and the search box.

It is hidden on screens narrower than 900px and in print.

- The width is set with :confval:`sidebarwidth`.
- The logo and the title are described in :ref:`sidebar-header`.
- To change what is in it, see :ref:`sidebar-contents`.

Related bars
------------

The related (navigation) bars above and below the body show where the page is
in the document. ``relbar = "false"`` hides them (see :confval:`relbar`).

At their right end they have copies of the buttons described below.

.. _buttons:

Buttons
-------

These buttons are at the top right of the window, from left to right:

.. list-table::
   :header-rows: 1
   :widths: 30 45 25

   * - Button
     - What it does
     - Option
   * - Sidebar
     - Hides and shows the sidebar
     - :confval:`sidebar_toggle`
   * - Color scheme
     - Goes through auto, light and dark (see :doc:`color-schemes`)
     - :confval:`color_scheme_toggle`
   * - Index
     - Goes to the general index
     - :confval:`relation_buttons`
   * - Module index
     - Goes to the Python module index
     - :confval:`relation_buttons`
   * - Previous page, next page
     - Go to the previous and to the next page
     - :confval:`relation_buttons`

The tooltip of each button says what it does. Where there is no previous or
next page, an empty space keeps the other buttons in place. There is no index
button with ``html_use_index = False``.

The module index button is shown only when the project documents Python
modules, for example with ``sphinx.ext.autodoc``: Sphinx then writes an index of
them. There is no such index, and no button, with
``html_domain_indices = False``.

Hidden sidebar
~~~~~~~~~~~~~~

A hidden sidebar stays hidden on the next pages, until the browser tab is
closed. On screens narrower than 900px, the button shows the sidebar over the
body; a click on a link in it or anywhere outside it closes it again.

.. _access-keys:

Access keys
~~~~~~~~~~~

The page buttons have Sphinx's access keys: :kbd:`I` for the index, :kbd:`P`
for the previous and :kbd:`N` for the next page. The module index has none. The
keys to hold with them depend on the browser and the system, for example :kbd:`Alt` in Chrome on
Windows, and :kbd:`Control` and :kbd:`Option` on macOS.

Fading
~~~~~~

The buttons fade out 10 seconds after a page is loaded. A faint trace of them
stays, and clicks go through it to the page under them. They come back when
the mouse rests on them for a moment or when one of them has the keyboard
focus, and fade out again 3 seconds after the mouse leaves them.

They fade only where a mouse can hover; on touch screens they always stay.
:confval:`buttons_fade_delay` sets the time or turns the fading off. The
buttons in the related bars do not fade.

Body and footer
---------------

The body takes the rest of the width; :confval:`body_max_width` limits it. The
footer is at the bottom of the body column, also on a short page. See
:ref:`footer` to change it.

Print
-----

Pages are printed in the light colors, without the sidebar and the buttons.
