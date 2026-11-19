"""mekki: a simple Sphinx HTML theme."""

from __future__ import annotations

import os
from importlib.metadata import version
from typing import Any

from docutils.nodes import Node
from sphinx.application import Sphinx

__version__ = version("mekki")


def update_page_context(app: Sphinx, pagename: str, templatename: str, context: dict, doctree: Node) -> None:
    # show the local toc only when the page actually has toc entries
    if "display_toc" in context:
        context["display_toc"] = app.builder.env.toc_num_entries[pagename] > 0


def setup(app: Sphinx) -> dict[str, Any]:

    # register the mekki theme
    app.add_html_theme("mekki", os.path.abspath(os.path.dirname(__file__)))

    # localtoc
    app.connect("html-page-context", update_page_context)

    return {
        "version": __version__,
        "parallel_read_safe": True,
        "parallel_write_safe": True,
    }
