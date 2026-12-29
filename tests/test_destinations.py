# SPDX-License-Identifier: MIT
"""Independent positive and negative checks of the Pages destination contract."""

import tempfile
import unittest
from pathlib import Path

from tools.check_destinations import DESTINATIONS, check_local, check_revision


class DestinationTests(unittest.TestCase):
    def fixture(self, root):
        for path, anchors in DESTINATIONS.items():
            body = "".join(f'<section id="{anchor}"></section>' for anchor in anchors)
            (root / path).write_text(
                f"<html><body>{body}</body></html>", encoding="utf-8"
            )

    def test_exact_anchors(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.fixture(root)
            check_local(root)

    def test_missing_anchor(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.fixture(root)
            (root / "02-methodology.html").write_text(
                '<html><body><p>HB-001 and HB-002</p><section id="HB-001"></section></body></html>',
                encoding="utf-8",
            )
            with self.assertRaises(ValueError):
                check_local(root)

    def test_initial_assessment_anchor_case_sensitive(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.fixture(root)
            method = root / "02-methodology.html"
            method.write_text(method.read_text(encoding="utf-8").replace("HB-004", "hb-004"),
                              encoding="utf-8")
            with self.assertRaises(ValueError):
                check_local(root)

    def test_expected_revision(self):
        revision = "a" * 40
        check_revision(f'{{"revision": "{revision}"}}', revision)
        with self.assertRaises(ValueError):
            check_revision('{"revision": "stale"}', revision)

    def test_missing_page(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            self.fixture(root)
            (root / "04-conventions.html").unlink()
            with self.assertRaises(FileNotFoundError):
                check_local(root)


if __name__ == "__main__":
    unittest.main()

