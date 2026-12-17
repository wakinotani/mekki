Installation
============

``mekki`` needs Python 3.11 or later and Sphinx 8 or later.

Install the package
-------------------

.. code-block:: console
   :caption: Shell

   $ pip install mekki

With `uv <https://docs.astral.sh/uv/>`_, add it to your project instead:

.. code-block:: console
   :caption: Shell

   $ uv add mekki

Use the theme
-------------

Set ``html_theme`` in your ``conf.py``. No entry in ``extensions`` is needed.

.. code-block:: python
   :caption: conf.py

   html_theme = "mekki"

Then build your project as usual:

.. code-block:: console
   :caption: Shell

   $ sphinx-build -b html source build/html

Set options
-----------

The theme works without any options. To change something, add
``html_theme_options`` to ``conf.py``. The values are strings, also the
numbers and ``"true"`` / ``"false"``:

.. code-block:: python
   :caption: conf.py

   html_theme_options = {
       "sidebarwidth": "280",
       "show_version": "true",
   }

See :doc:`options` for all of them.

Upgrade
-------

.. code-block:: console
   :caption: Shell

   $ pip install --upgrade mekki

A new version can change the look of your pages. The :doc:`changelog` says
what is different.
