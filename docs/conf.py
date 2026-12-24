"""Sphinx configuration of the mekki documentation (see Makefile)."""

from importlib.metadata import version as package_version

project = "mekki"
author = "Yoshiyuki Wakinotani"
copyright = "2026, Yoshiyuki Wakinotani"
version = release = package_version("mekki")

# the pages are written in English; the Japanese ones are built with
# -D language=ja and the translations in locales/ja/LC_MESSAGES/*.po
language = "en"
locale_dirs = ["locales"]
gettext_compact = False  # one .po file per page

extensions = [
    "myst_parser",  # changelog.md, which includes ../release-notes/*.md
    "sphinx_copybutton",
    "mekki_search_ja",  # the search of the Japanese pages; does nothing for the English ones
]
# copy the commands without the prompt
copybutton_prompt_text = "$ "
exclude_patterns = ["_build"]
templates_path = ["_templates"]
html_static_path = ["_static"]
html_css_files = ["custom.css"]

html_theme = "mekki"
html_title = f"mekki {version}"
html_short_title = "mekki"  # in the sidebar, which shows the version itself
html_theme_options = {
    "pygments_style_light": "tango",
    "pygments_style_dark": "one-dark",
    "show_sidebar_version": "true",
}
html_sidebars = {
    # mekki's default sidebar after the links between the languages
    "**": ["languages.html", "globaltoc.html", "sourcelink.html", "searchbox.html"],
}
