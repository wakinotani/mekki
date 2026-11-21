"""mekki: a simple Sphinx HTML theme."""

from __future__ import annotations

import os
from importlib.metadata import version
from typing import Any

from sphinx.application import Sphinx

__version__ = version("mekki")


def setup(app: Sphinx) -> dict[str, Any]:

    # register the mekki theme
    app.add_html_theme("mekki", os.path.abspath(os.path.dirname(__file__)))

    return {
        "version": __version__,
        "parallel_read_safe": True,
        "parallel_write_safe": True,
    }
