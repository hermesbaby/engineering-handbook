# SPDX-License-Identifier: MIT
"""Regression witnesses for the common development workflow."""

import unittest
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
METHODOLOGY = ROOT / "docs/02-methodology.md"
FIGURE = ROOT / "docs/_figures/development-workflow.drawio.svg"


class MethodologyTests(unittest.TestCase):
    def test_initial_assessment_identity_and_entry_exit_conditions(self):
        text = METHODOLOGY.read_text(encoding="utf-8")
        self.assertIn("## Initial Assessment ^HB-004", text)
        self.assertIn("0. Initial Assessment", text)
        self.assertIn("## Definition of Ready", text)
        self.assertIn("## Definition of done", text)

    def test_editable_and_rendered_workflow_preserve_feedback(self):
        svg = ElementTree.parse(FIGURE).getroot()
        graph = ElementTree.fromstring(svg.attrib["content"])
        cells = {c.attrib["id"]: c for c in graph.iter("mxCell")}
        self.assertEqual(cells["initial-assessment"].get("value"), "0. Initial Assessment")
        self.assertTrue(any(c.get("source") == "initial-assessment" and c.get("target") == "R"
                            for c in cells.values()))
        rendered = set(svg.itertext())
        self.assertIn("0. Initial Assessment", rendered)
        for n in range(1, 9):
            self.assertIn(f"F{n}", rendered)
            self.assertTrue(any(c.get("value") == f"F{n}" for c in cells.values()))
        self.assertEqual(sum("dashed=1" in c.get("style", "") and c.get("source") is not None
                             for c in cells.values()), 8)


if __name__ == "__main__":
    unittest.main()
