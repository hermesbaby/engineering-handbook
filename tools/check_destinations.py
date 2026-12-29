# SPDX-License-Identifier: MIT
"""Verify the actual handbook pages and exact published fragment destinations."""

import argparse
import json
import re
import time
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import URLError
from urllib.parse import urljoin
from urllib.request import urlopen

PUBLIC_BASE = "https://hermesbaby.github.io/engineering-handbook/"
DESTINATIONS = {
    "index.html": (),
    "02-methodology.html": ("HB-001", "HB-002", "HB-004"),
    "04-conventions.html": ("HB-003",),
}


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.html = False
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        self.html |= tag == "html"
        self.ids.update(value for key, value in attrs if key == "id" and value)


def check_page(path, text):
    page = Page()
    page.feed(text)
    missing = set(DESTINATIONS[path]) - page.ids
    if not page.html or missing:
        msg = f"{path}: missing HTML document or exact anchors {sorted(missing)}"
        raise ValueError(msg)


def check_local(root):
    for path in DESTINATIONS:
        check_page(path, (root / path).read_text(encoding="utf-8"))


def check_revision(text, revision):
    if not re.fullmatch(r"(?:[0-9a-f]{40}|[0-9a-f]{64})", revision):
        msg = "Expected full source revision"
        raise ValueError(msg)
    if json.loads(text) != {"revision": revision}:
        msg = "Public site source revision differs from the verified build"
        raise ValueError(msg)


def verify_url(url, check):
    for attempt in range(6):
        try:
            with urlopen(url, timeout=15) as response:
                if response.status != 200 or response.geturl() != url:
                    msg = f"Unexpected destination response: {response.geturl()}"
                    raise ValueError(msg)
                check(response.read().decode("utf-8"))
            return
        except (URLError, ValueError):
            if attempt == 5:
                raise
            time.sleep(5)


def check_index(text, revision):
    """Check that the public index represents the same verified source revision."""
    index = json.loads(text)
    assert index["format"] == "tracey-interchange"
    assert index["purpose"] == "inventory"
    assert index["validity"] == "valid" and index["selection"]["complete"]
    assert index["contentProfile"] == "reference-only"
    assert index["project"]["id"] == "engineering-handbook"
    assert {item["identity"]["id"] for item in index["items"]} == {
        "HB-001",
        "HB-002",
        "HB-003",
        "HB-004",
    }
    assert {entry["revisionId"] for entry in index["versionControlProvenance"]} == {
        revision
    }
    assert {entry["uri"] for entry in index["destinations"]} == {
        urljoin(PUBLIC_BASE, path) + "#" + anchor
        for path, anchors in DESTINATIONS.items()
        for anchor in anchors
    }


def check_public(base, revision):
    if base.rstrip("/") + "/" != PUBLIC_BASE:
        msg = f"Unexpected deployment URL: {base}"
        raise ValueError(msg)
    stamp = urljoin(PUBLIC_BASE, "source-revision.json")
    verify_url(stamp, lambda text: check_revision(text, revision))
    verify_url(
        urljoin(PUBLIC_BASE, "index.tracey.json"),
        lambda text: check_index(text, revision),
    )
    for path in DESTINATIONS:
        url = PUBLIC_BASE if path == "index.html" else urljoin(PUBLIC_BASE, path)
        verify_url(url, lambda text, path=path: check_page(path, text))
        print(f"Verified published page and anchors: {url}")
    verify_url(stamp, lambda text: check_revision(text, revision))
    print(f"Verified public source revision: {revision}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--directory", type=Path)
    source.add_argument("--public")
    parser.add_argument("--revision")
    args = parser.parse_args()
    if args.directory:
        check_local(args.directory)
        print("Verified local HTML pages and exact handbook anchors.")
    else:
        if not args.revision:
            parser.error("--public requires --revision")
        check_public(args.public, args.revision)

