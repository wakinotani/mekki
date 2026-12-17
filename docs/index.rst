mekki
=====

A simple, lightweight `Sphinx <https://www.sphinx-doc.org>`_ HTML theme.
These pages are shown with it.

- **Light and dark colors**, as the system prefers or as the reader chooses
  with a button.
- **A sidebar of the full height** that scrolls on its own and can be hidden.
- **Buttons at the top right** to the indices and to the previous and the next
  page, always within reach.
- **No web fonts and no files from other sites**: the fonts of the reader's
  system are used.
- **Built on Sphinx's** ``basic`` **theme**, so its search, index and
  accessibility markup are kept.

To start, install the package:

.. code-block:: console
   :caption: Shell

   $ pip install mekki

Then set the theme in the ``conf.py`` of your existing Sphinx project:

.. code-block:: python
   :caption: conf.py

   html_theme = "mekki"

Finally, build your project as usual:

.. code-block:: console
   :caption: Shell

   $ sphinx-build -b html source build/html

Enjoy writing docs!

Table of Contents
-----------------

.. toctree::
   :caption: Guide
   :maxdepth: 2

   installation
   layout
   color-schemes
   customization

.. toctree::
   :caption: Reference
   :maxdepth: 2

   options
   gallery
   changelog

Links
-----

- `Source code <https://github.com/wakinotani/mekki>`_ and
  `issues <https://github.com/wakinotani/mekki/issues>`_ on GitHub
- `mekki on PyPI <https://pypi.org/project/mekki/>`_
