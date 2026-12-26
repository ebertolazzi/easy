# Sphinx configuration of the EASY macros web site.
# Build it with `rake doc` from the repository root (see README-DOC.md).
import os
import sys

sys.path.append(os.path.abspath("_ext"))

# -- Project information -----------------------------------------------------
project             = "EASY macros"
author              = "Enrico Bertolazzi"
html_show_copyright = False
version             = "6.0"
release             = "6.0"

# -- General configuration ---------------------------------------------------
needs_sphinx  = "7.0"
source_suffix = {".md": "markdown"}
master_doc    = "index"
language      = "en"

# _generated/ (SVG of the examples, PDF manuals) is not a source directory:
# it is read by the easyexample directive and by the download links
exclude_patterns = ["_*", "build", "README-DOC.md"]

extensions = [
    "myst_parser",
    "sphinx_design",
    "sphinx_copybutton",
    "easyexample",
]

myst_enable_extensions = [
    "attrs_inline",
    "colon_fence",
    "deflist",
    "dollarmath",
    "fieldlist",
    "html_image",
    "smartquotes",
]
myst_heading_anchors = 3

# -- Options for HTML output -------------------------------------------------
html_theme       = "pydata_sphinx_theme"
html_title       = "EASY macros"
html_logo        = "_static/logo.png"
html_favicon     = "_static/logo.png"
html_static_path = ["_static/"]
html_css_files   = ["custom.css"]
html_last_updated_fmt = None

html_theme_options = {
    "logo": {"text": "EASY macros", "alt_text": "EASY macros - home"},
    "github_url": "https://github.com/ebertolazzi/easy",
    "navbar_align": "left",
    "navbar_end": ["theme-switcher", "navbar-icon-links"],
    "header_links_before_dropdown": 7,
    "show_nav_level": 1,
    "navigation_depth": 3,
    "show_toc_level": 2,
    "secondary_sidebar_items": ["page-toc"],
    "footer_start": ["copyright"],
    "footer_center": [],
    "footer_end": ["sphinx-version"],
    "show_prev_next": False,
    "back_to_top_button": True,
    "pygments_light_style": "tango",
    "pygments_dark_style": "monokai",
}
html_sidebars = {"index": []}
html_context  = {"default_mode": "auto"}
