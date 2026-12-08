"""Sphinx configuration for pacs008 documentation."""

from pacs008 import __version__

project = "pacs008"
copyright = "2026, Sebastien Rousseau"
author = "Sebastien Rousseau"
# Read from the package so the docs can never name a stale release.
release = __version__

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.viewcode",
    "sphinx.ext.napoleon",
    "sphinx_autodoc_typehints",
    "myst_parser",
    "sphinx_design",
]

templates_path = ["_templates"]
# WEBSITE-RUNBOOK.md is the hosting runbook for docs.pacs008.com, kept
# beside the sources but not published as a page.
exclude_patterns = ["_build", "_extra", "Thumbs.db", ".DS_Store", "WEBSITE-RUNBOOK.md"]

html_theme = "pydata_sphinx_theme"
html_static_path = ["_static"]
# Copied verbatim to the site root: the 404 page the Worker serves for any
# missing path, robots.txt and the RFC 9116 security.txt (also under
# .well-known/).
html_extra_path = ["_extra"]

html_theme_options = {
    "github_url": "https://github.com/sebastienrousseau/pacs008",
    "show_toc_level": 2,
}

autodoc_member_order = "bysource"
autodoc_typehints = "description"

myst_enable_extensions = [
    "colon_fence",
    "deflist",
]
