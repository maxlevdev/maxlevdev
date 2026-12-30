#!/usr/bin/env python3
"""Check internal links and images in README.md and the portfolio pages.

Covers README.md, every *.html page and url(...) in every *.css file. A link is
broken when its target file is missing, is outside the repository, is a directory
without index.html, or lacks the #fragment. Links to the published GitHub Pages
site are resolved to files in this repository. Other external URLs are not
fetched, so the check needs no network.

Usage: python3 tools/check_links.py [ROOT]
"""
from __future__ import annotations

import re
import sys
from functools import lru_cache
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

SITE = "https://maxlevdev.github.io/maxlevdev"
CODE = re.compile(r"^(```|~~~).*?^\1[^\n]*$|(`+)(?!`).+?(?<!`)\2(?!`)", re.S | re.M)
MD_LINK = re.compile(r"\]\(\s*(?:<([^>\n]*)>|([^\s)]+))")
MD_REF = re.compile(r"^ {0,3}\[[^\]\n]+\]:\s*<?([^\s>]+)", re.M)
MD_HEADING = re.compile(r"^#{1,6}\s+(.+?)\s*#*$", re.M)
CSS_URL = re.compile(r"""url\(\s*["']?([^"')]+)""")


class Page(HTMLParser):
    def __init__(self, text: str) -> None:
        super().__init__()
        self.links: list[tuple[int, str]] = []
        self.ids: set[str] = set()
        self.feed(text)
        self.close()

    def handle_starttag(self, tag, attrs):
        line = self.getpos()[0]
        for name, value in attrs:
            if value is None:
                continue
            if name == "id" or (tag == "a" and name == "name"):
                self.ids.add(value)
            elif name in ("href", "src", "poster"):
                self.links.append((line, value.strip()))
            elif name == "srcset":
                self.links += [(line, c.split()[0]) for c in value.split(",") if c.strip()]


def heading_ids(text: str) -> set[str]:
    """Anchor names GitHub generates for Markdown headings."""
    ids: set[str] = set()
    for title in MD_HEADING.findall(text):
        title = re.sub(r"!?\[([^\]]*)\]\([^)]*\)|<[^>]+>", r"\1", title)
        slug = re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")
        name, n = slug, 0
        while name in ids:
            n += 1
            name = f"{slug}-{n}"
        ids.add(name)
    return ids


@lru_cache(maxsize=None)
def scan(path: Path) -> tuple[list[tuple[int, str]], set[str]]:
    """Return the (line, link) pairs and the anchors of one file."""
    text = path.read_text(encoding="utf-8")
    if path.suffix == ".css":
        return [(text.count("\n", 0, m.start()) + 1, m[1].strip()) for m in CSS_URL.finditer(text)], set()
    if path.suffix == ".html":
        page = Page(text)
        return page.links, page.ids
    ids = heading_ids(re.sub(r"^(```|~~~).*?^\1[^\n]*$", "", text, flags=re.S | re.M))
    # Blank out code but keep newlines, so line numbers stay right.
    text = CODE.sub(lambda m: re.sub(r"[^\n]", " ", m[0]), text)
    page = Page(text)
    links = [
        (text.count("\n", 0, m.start()) + 1, next(g for g in m.groups() if g is not None))
        for pattern in (MD_LINK, MD_REF)
        for m in pattern.finditer(text)
    ]
    return sorted(page.links + links), page.ids | ids


def problem(root: Path, source: Path, link: str) -> str | None:
    """Return why an internal link is broken, or None if it is fine or external."""
    base = source.parent
    if link == SITE or link.startswith((SITE + "/", SITE + "#", SITE + "?")):
        base, link = root, link[len(SITE):].lstrip("/") or "./"
    url = urlsplit(link)
    if url.scheme or url.netloc:
        return None
    target = source
    if url.path:
        target = (base / unquote(url.path)).resolve()
    elif base != source.parent:
        target = root
    if not target.is_relative_to(root):
        return "points outside the repository"
    if target.is_dir():
        target /= "index.html"
    if not target.is_file():
        return f"{target.relative_to(root)} does not exist"
    fragment = unquote(url.fragment)
    if fragment and target.suffix in (".html", ".md"):
        if fragment not in scan(target)[1] and not (target.suffix == ".html" and fragment == "top"):
            return f"no #{fragment} in {target.relative_to(root)}"
    return None


def main(argv: list[str]) -> int:
    root = Path(argv[0] if argv else Path(__file__).parent.parent).resolve()
    files = [p for p in [root / "README.md"] if p.is_file()]
    files += sorted([*root.rglob("*.html"), *root.rglob("*.css")])
    if not files:
        print(f"no files to check in {root}")
        return 1
    total = failed = 0
    for path in files:
        for line, link in scan(path)[0]:
            total += 1
            why = problem(root, path, link)
            if why:
                failed += 1
                print(f"FAIL {path.relative_to(root)}:{line}: {link} ({why})")
    print(f"{len(files)} files, {total} links scanned, {failed} broken")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
