# SPDX-License-Identifier: MIT
"""Standalone handbook: the inventory is explicitly enabled by its publisher."""

import os
import shutil
import subprocess
from typing import ClassVar

from sphinx.errors import ExtensionError
from sphinx.transforms.post_transforms.images import ImageConverter

project = "engineering-handbook"
author = "HermesBaby contributors"
extensions = ["myst_parser", "sphinx_filetree", "sphinx_tracey"]
root_doc = "index"
exclude_patterns = ["_build", "**/_figures/**", "_theme/**"]
myst_enable_extensions = ["deflist"]
# HermesBaby HTML presentation; keep the project-specific Sphinx/PDF setup.
html_theme = "sphinx_material"
html_title = "HermesBaby Engineering Handbook"
# Reference the unmodified organization mark at its immutable central source.
html_logo = (
    "https://raw.githubusercontent.com/hermesbaby/.github/"
    "7970ed08663f67b9431c232e7ff73340747ffdcb/"
    "branding/hermesbaby-favicon.svg"
)
html_favicon = html_logo
html_static_path = ["_theme/static"]
html_css_files = ["custom.css"]
templates_path = ["_theme/templates"]
html_show_sourcelink = True
html_sidebars = {
    "**": ["logo-text.html", "globaltoc.html", "localtoc.html", "searchbox.html"]
}
html_theme_options = {
    "repo_url": "https://github.com/hermesbaby/engineering-handbook",
    "repo_name": "Code",
    "nav_title": html_title,
    "globaltoc_depth": 3,
    "globaltoc_collapse": "true",
    "globaltoc_includehidden": "true",
    "localtoc_label_text": "On this page",
    # Retain Tracey view classes used by the extension stylesheet.
    "table_no_strip": ["tracey-view"],
}
html_context = {"_pdf_basename": project}
html_baseurl = "https://hermesbaby.github.io/engineering-handbook/"
tracey_inventory = os.environ.get("HANDBOOK_INVENTORY", "")
latex_engine = "pdflatex"
latex_documents = [
    (root_doc, "engineering-handbook.tex", "Engineering Handbook", author, "howto")
]
latex_elements = {"papersize": "a4paper", "pointsize": "10pt", "figure_align": "!htb"}


class SvgToPdfConverter(ImageConverter):
    conversion_rules: ClassVar = [("image/svg+xml", "application/pdf")]

    def is_available(self):
        if shutil.which("inkscape") is None:
            raise ExtensionError("Inkscape is required for vector PDF figures")
        return True

    def convert(self, source, destination):
        subprocess.run(
            [
                "inkscape",
                str(source),
                "--export-type=pdf",
                f"--export-filename={destination}",
            ],
            check=True,
            capture_output=True,
        )
        return True


def _material_cache_compatibility(app):
    # sphinx-material 0.0.36 puts callable classes in html_context at
    # builder-inited. Sphinx 9 cannot cache that configuration. Move
    # those helpers into the per-page context instead of silencing warnings.
    if app.builder.format == "html" and app.config.html_theme == "sphinx_material":
        from sphinx_material import update_table_classes

        # Theme auto-loading happens after config-inited in Sphinx 9.
        update_table_classes(app, app.config)
        for key in ("table_fix", "derender_toc"):
            app.config.html_context.pop(key, None)


def _material_page_context(app, pagename, templatename, context, doctree):
    if app.config.html_theme == "sphinx_material":
        from sphinx_material import get_html_context

        context.update(get_html_context())


def setup(app):
    app.connect("builder-inited", _material_cache_compatibility, priority=600)
    app.connect("html-page-context", _material_page_context)
    app.add_post_transform(SvgToPdfConverter)
