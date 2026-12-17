# mekki

A simple, lightweight [Sphinx](https://www.sphinx-doc.org) HTML theme.

Documentation: <https://wakinotani.github.io/mekki/> ([Japanese](https://wakinotani.github.io/mekki/ja/))

- **Light and dark colors**, as the system prefers or as the reader chooses with a button.
- **A sidebar of the full height** that scrolls on its own and can be hidden.
- **Buttons at the top right** to the indices and to the previous and the next page, always within reach.
- **No web fonts and no files from other sites**: the fonts of the reader's system are used.
- **Built on Sphinx's `basic` theme**, so its search, index and accessibility markup are kept.

## Installation

`mekki` needs Python 3.11 or later and Sphinx 8 or later.

```shell
pip install mekki
```

## Usage

Set the theme in the `conf.py` of your Sphinx project:

```python
html_theme = "mekki"
```

The theme works without any options. To change something, set `html_theme_options`, for example:

```python
html_theme_options = {
    "sidebarwidth": "280",
    "default_color_scheme": "light",
}
```

More in the documentation:

- [Theme options](https://wakinotani.github.io/mekki/options.html): all of them, with their defaults
- [Layout](https://wakinotani.github.io/mekki/layout.html) and [color schemes](https://wakinotani.github.io/mekki/color-schemes.html)
- [Customization](https://wakinotani.github.io/mekki/customization.html): the logo, the sidebar, the footer, the fonts and your own CSS
- [Gallery](https://wakinotani.github.io/mekki/gallery.html): how the theme looks
- [Changelog](https://wakinotani.github.io/mekki/changelog.html)

Enjoy writing docs!
