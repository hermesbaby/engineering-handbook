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
exclude_patterns = ["_build", "**/_figures/**"]
myst_enable_extensions = ["deflist"]
html_theme = "alabaster"
html_title = "HermesBaby Engineering Handbook"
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


def setup(app):
    app.add_post_transform(SvgToPdfConverter)
