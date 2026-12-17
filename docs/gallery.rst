Gallery
=======

This page shows how ``mekki`` displays the usual parts of a document. Switch
the color scheme with the button at the top right to see both. "Show Source"
in the sidebar has the markup.

Text
----

*Emphasis*, **strong**, ``inline code``, :kbd:`Ctrl` + :kbd:`C`, H\ :sub:`2`\ O,
x\ :sup:`2`, a link to `Sphinx <https://www.sphinx-doc.org>`_, to
:doc:`options` and to :confval:`relbar`, and a footnote [#note]_.

    A block quote is indented from the text around it.

.. [#note] The text of the footnote.

Headings
--------

This section has a heading of the second level.

Third level
~~~~~~~~~~~

A heading of the third level has a lighter line.

Fourth level
^^^^^^^^^^^^

From the fourth level on, there is no line.

Lists
-----

- A bullet list
- with a nested one

  - first
  - second

#. A numbered list
#. with two entries

Term
   The definition of the term.

Another term
   Its definition.

:Field: A field list
:Other: with two fields

Code blocks
-----------

.. code-block:: python

   def greet(name: str) -> str:
       """Return a greeting."""
       return f"Hello, {name}!"

With a caption, line numbers and a highlighted line:

.. code-block:: python
   :caption: greet.py
   :linenos:
   :emphasize-lines: 2

   for name in ("Alice", "Bob"):
       print(greet(name))

Tables
------

.. table:: A table with a caption

   ======  ======  =======
   A       B       A and B
   ======  ======  =======
   False   False   False
   True    False   False
   False   True    False
   True    True    True
   ======  ======  =======

Figures
-------

.. figure:: _static/figure.svg
   :alt: A page with a sidebar

   A figure with a caption.

Boxes
-----

.. note:: A note.

.. seealso:: A reference to something else.

.. tip:: A tip.

.. hint:: A hint.

.. important:: Something important.

.. attention:: Something to pay attention to.

.. caution:: Something to be careful with.

.. warning:: A warning.

.. danger:: A danger.

.. error:: An error.

.. admonition:: A title of your own

   A box with any title.

.. topic:: A topic

   A topic is a block of its own with a title.

.. versionadded:: 0.1.0
   A change of a version.

API descriptions
----------------

.. py:function:: example(path, encoding="utf-8")
   :no-index-entry:

   Read a file and return its text.

   :param path: The file to read.
   :type path: str
   :param encoding: The encoding of the file.
   :type encoding: str
   :returns: The text of the file.
   :rtype: str
   :raises FileNotFoundError: If there is no such file.
