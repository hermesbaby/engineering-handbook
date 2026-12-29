# SPDX-License-Identifier: MIT
"""Independent acceptance witness for the moved engineering sections."""

import sys
from pathlib import Path

from sphinx_tracey.tif import load, verify_source_bytes

model = load(Path(sys.argv[1]))
assert model["validity"] == "valid", model["diagnostics"]
assert model["selection"]["complete"]
assert model["contentProfile"] == "reference-only"
assert model["project"]["id"] == "engineering-handbook"
expected = {"HB-001", "HB-002", "HB-003", "HB-004"}
assert {a["identity"]["id"] for a in model["items"]} == expected
assert all(a["scope"]["kind"] == "section" for a in model["items"])
assert set(verify_source_bytes(model, Path.cwd()).values()) == {"verified"}
assert not model["selection"].get("externalProjects")
print(
    "Standalone handbook: four stable shared sections, verified byte witnesses and no consumer imports."
)

