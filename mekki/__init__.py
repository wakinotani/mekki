"""mekki: a simple Sphinx HTML theme."""

from __future__ import annotations

import os
from importlib.metadata import version
from typing import Any

from pygments.token import Text
from pygments.util import ClassNotFound
from sphinx.application import Sphinx
from sphinx.highlighting import PygmentsBridge
from sphinx.jinja2glue import BuiltinTemplateLoader
from sphinx.util import logging

__version__ = version("mekki")

logger = logging.getLogger(__name__)

RESET = (
    "{ color: inherit; background-color: transparent; font-weight: inherit; font-style: inherit; "
    "text-decoration: inherit; border: none }"
)


def colored_classes(formatter: Any) -> set[str]:
    """Return the token classes that a Pygments HTML formatter styles."""
    return {cls for cls, (style, _ttype, _level) in formatter.class2style.items() if cls and style}


def pygments_css(formatter: Any, reset_classes: set[str], prefixes: list[str]) -> str:
    """Return the CSS rules that color code with a Pygments formatter.

    Every rule is scoped to ``<prefix> .highlight``, so that it applies only
    under the given selectors (one color scheme; mekki.css.jinja wraps them
    in the right @media) and wins over pygments.css. The token classes in
    ``reset_classes``, colored by other styles, are reset first, so that
    none of their colors is left, then the tokens of ``formatter`` (style
    "none": no colors) are colored. The backgrounds of the code blocks and of
    their highlighted lines are left to mekki's colors.
    """
    roots = [f"{prefix} .highlight" for prefix in prefixes]
    text = formatter.class2style[formatter.ttype2class[Text]][0] if Text in formatter.ttype2class else ""
    tokens = formatter.get_token_style_defs(roots)
    if not (reset_classes or text or tokens):
        return ""
    # the text color of the style (or the page's), after a reset of the others
    if "color:" not in text:
        text = "; ".join(filter(None, ["color: inherit", text]))
    lines = [f"{', '.join(roots)} {{ {text} }}"]
    lines += [f"{', '.join(f'{root} .{cls}' for root in roots)} {RESET}" for cls in sorted(reset_classes)]
    lines += tokens
    return "\n".join(lines)


def add_template_globals(app: Sphinx) -> None:
    """Give mekki.css.jinja the function that writes the code colors of the
    pygments_style_light and pygments_style_dark options."""
    builder = app.builder
    highlighter = getattr(builder, "highlighter", None)
    templates = getattr(builder, "templates", None)
    if not isinstance(highlighter, PygmentsBridge) or not isinstance(templates, BuiltinTemplateLoader):
        return
    formatters: dict[str, Any] = {}  # mekki.css.jinja asks for a style more than once: warn once

    def formatter(style: str) -> Any:
        if style not in formatters:
            try:
                formatters[style] = PygmentsBridge("html", style or "none").get_formatter()
            except ClassNotFound:
                logger.warning("mekki: unknown Pygments style %r, using 'none'", style)
                formatters[style] = PygmentsBridge("html", "none").get_formatter()
        return formatters[style]

    def css(style: str, prefixes: list[str], *others: str) -> str:
        # reset the colors of pygments_style (pygments.css) and of the other given styles
        reset = colored_classes(highlighter.get_formatter())
        for other in others:
            if other:
                reset |= colored_classes(formatter(other))
        return pygments_css(formatter(style), reset, prefixes)

    templates.environment.globals["mekki_pygments_css"] = css


def setup(app: Sphinx) -> dict[str, Any]:

    # register the mekki theme
    app.add_html_theme("mekki", os.path.abspath(os.path.dirname(__file__)))

    # the pygments_style_light / pygments_style_dark options: code colors in mekki.css
    app.connect("builder-inited", add_template_globals)

    return {
        "version": __version__,
        "parallel_read_safe": True,
        "parallel_write_safe": True,
    }
