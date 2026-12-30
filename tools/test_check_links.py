#!/usr/bin/env python3
"""Tests for check_links.py. Run: python3 tools/test_check_links.py"""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / "check_links.py"


class CheckLinks(unittest.TestCase):
    def check(self, files: dict[str, str]) -> tuple[int, str]:
        with tempfile.TemporaryDirectory() as tmp:
            for name, text in files.items():
                path = Path(tmp, name)
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8")
            p = subprocess.run([sys.executable, str(SCRIPT), tmp], capture_output=True, text=True)
            return p.returncode, p.stdout + p.stderr

    def assertOk(self, files):
        code, out = self.check(files)
        self.assertEqual(code, 0, out)

    def assertBroken(self, files, where):
        code, out = self.check(files)
        self.assertEqual(code, 1, out)
        self.assertIn(where, out)

    def test_valid_links_pass(self):
        self.assertOk({
            "README.md": '[a](sub/) ![i](a%20b.svg "t") <img src="a b.svg">',
            "a b.svg": "", "sub/index.html": '<a href="../page.html?x=1#top">x</a>',
            "page.html": '<h1 id="top">x</h1><a href="#top">x</a><a href="#">x</a>',
        })

    def test_missing_page_reports_file_and_line(self):
        self.assertBroken({"index.html": '<p>\n<a href="gone.html">x</a>'}, "index.html:2: gone.html")

    def test_missing_html_image(self):
        self.assertBroken({"index.html": '<img src="gone.png">'}, "gone.png")

    def test_missing_srcset_image(self):
        self.assertBroken({"index.html": '<img srcset="gone.png 2x">'}, "gone.png")

    def test_missing_fragment_in_other_page(self):
        self.assertBroken({"index.html": '<a href="b.html#no">x</a>', "b.html": '<p id="yes">'}, "b.html#no")

    def test_directory_without_index(self):
        self.assertBroken({"index.html": '<a href="sub/">x</a>', "sub/x.txt": ""}, "sub/")

    def test_missing_markdown_image(self):
        self.assertBroken({"README.md": "x\n\n![i](gone.png)"}, "README.md:3: gone.png")

    def test_missing_markdown_html_image(self):
        self.assertBroken({"README.md": '<img src="gone.jpg">'}, "gone.jpg")

    def test_markdown_heading_fragment(self):
        self.assertOk({"README.md": "## C++ & Assembly\n[x](#c--assembly)"})
        self.assertBroken({"README.md": "## Yes\n[x](#no)"}, "#no")

    def test_markdown_code_is_ignored(self):
        self.assertOk({"README.md": "```\n[x](gone.md)\n```\n`[x](gone.md)`"})

    def test_own_pages_url_is_checked_locally(self):
        self.assertBroken({"README.md": "[x](https://maxlevdev.github.io/maxlevdev/gone/)"}, "/gone/")
        self.assertOk({"README.md": "[x](https://maxlevdev.github.io/maxlevdev/)", "index.html": ""})

    def test_external_links_are_ignored(self):
        self.assertOk({"README.md": "[x](https://example.com/gone) [m](mailto:a@example.com)"})

    def test_link_outside_repository(self):
        self.assertBroken({"index.html": '<a href="../../../../../../etc/passwd">x</a>'}, "passwd")

    def test_missing_css_url(self):
        self.assertBroken({"a.css": "p{}\nb{background:url('gone.png')}"}, "a.css:2: gone.png")


if __name__ == "__main__":
    unittest.main()
