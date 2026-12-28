# SPDX-License-Identifier: MIT
"""Verify the actual handbook pages and exact published fragment destinations."""

import argparse
import time
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import URLError
from urllib.parse import urljoin
from urllib.request import urlopen

PUBLIC_BASE = "https://hermesbaby.github.io/engineering-handbook/"
DESTINATIONS = {
    "index.html": (),
    "02-methodology.html": ("HB-001", "HB-002"),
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


def check_public(base):
    if base.rstrip("/") + "/" != PUBLIC_BASE:
        msg = f"Unexpected deployment URL: {base}"
        raise ValueError(msg)
    for path in DESTINATIONS:
        url = PUBLIC_BASE if path == "index.html" else urljoin(PUBLIC_BASE, path)
        for attempt in range(6):
            try:
                with urlopen(url, timeout=15) as response:
                    if response.status != 200 or response.geturl() != url:
                        msg = f"Unexpected destination response: {response.geturl()}"
                        raise ValueError(msg)
                    check_page(path, response.read().decode("utf-8"))
                break
            except (URLError, ValueError):
                if attempt == 5:
                    raise
                time.sleep(5)
        print(f"Verified published page and anchors: {url}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--directory", type=Path)
    source.add_argument("--public")
    args = parser.parse_args()
    if args.directory:
        check_local(args.directory)
        print("Verified local HTML pages and exact handbook anchors.")
    else:
        check_public(args.public)
