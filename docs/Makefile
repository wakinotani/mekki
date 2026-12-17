# Build the documentation of mekki: English in _build/html, Japanese in
# _build/html/ja. Needs the "docs" dependency group of ../pyproject.toml.
#
#   make html     build both languages
#   make update   update locales/ja/LC_MESSAGES/*.po after the English pages
#                 were changed; then translate the new and the fuzzy entries
#   make clean    remove _build

SPHINXBUILD ?= sphinx-build
SPHINXINTL  ?= sphinx-intl
SPHINXOPTS  ?= -W --keep-going

.PHONY: html en ja update clean

html: en ja

en:
	$(SPHINXBUILD) -b html $(SPHINXOPTS) -d _build/doctrees/en . _build/html

ja:
	$(SPHINXBUILD) -b html $(SPHINXOPTS) -d _build/doctrees/ja -D language=ja . _build/html/ja

update:
	$(SPHINXBUILD) -b gettext $(SPHINXOPTS) -d _build/doctrees/gettext . _build/gettext
	$(SPHINXINTL) update -p _build/gettext -d locales -l ja

clean:
	rm -rf _build
