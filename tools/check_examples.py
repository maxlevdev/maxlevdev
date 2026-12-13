#!/usr/bin/env python3
"""Compile, assemble and run the code examples embedded in the handbook pages.

Every <div class="code-card" data-check="MODE"> block is extracted and checked.
Blocks without data-check (shell sessions, diagrams, concept sketches) are skipped.

Modes
  cpp-run   full C++ program: compile with sanitizers, run, expect exit 0
  cpp-body  C++ snippet: #include lines stay on top, the rest goes inside main()
  cpp-tu    C++ translation unit: compile only (-c)
  c-run     full C program: compile with sanitizers, run, expect exit 0
  c-tu      C translation unit: compile only (-c)
  nasm      NASM x86-64 source: assemble to ELF64
  nasm-run  NASM program with _start: assemble, link with ld, run
  gas-x64   GNU as x86-64 source: assemble
  gas-a64   AArch64 source: assemble with clang --target=aarch64-linux-gnu
  lab       block must match the file named in data-file (relative to the page);
            the lab itself is built and run by its Makefile in CI

Optional attributes
  data-prelude  text prepended before checking (e.g. NASM extern lines)
  data-expect   exact stdout expected from a *-run block

Usage: python3 tools/check_examples.py [--keep] [FILE.html ...]
"""
from __future__ import annotations

import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CARD = re.compile(
    r'<div class="code-card"(?P<attrs>[^>]*)>\s*<div class="code-head"><span>(?P<title>.*?)</span>'
    r'<span>(?P<tag>.*?)</span>.*?</div>\s*<pre><code[^>]*>(?P<code>.*?)</code></pre>',
    re.S,
)
ATTR = re.compile(r'([\w-]+)="([^"]*)"')

CXX = os.environ.get("CXX", "g++")
CC = os.environ.get("CC", "gcc")
CLANG = os.environ.get("CLANG", "clang")
SAN = ["-fsanitize=address,undefined", "-fno-sanitize-recover=all", "-g"]
CXXFLAGS = ["-std=c++23", "-Wall", "-Wextra", "-pedantic"]
CFLAGS = ["-std=c11", "-Wall", "-Wextra", "-pedantic"]


def text_of(fragment: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", fragment))


def run(cmd: list[str], cwd: Path, timeout: int = 60) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)


def as_body(code: str) -> str:
    head, body = [], []
    for line in code.splitlines():
        (head if line.lstrip().startswith("#include") else body).append(line)
    return "\n".join(head) + "\n\nint main() {\n" + "\n".join(body) + "\n}\n"


def check(mode: str, code: str, work: Path, expect: str | None) -> tuple[bool, str]:
    def ok(p: subprocess.CompletedProcess) -> bool:
        return p.returncode == 0

    if mode in ("cpp-run", "cpp-body", "cpp-tu"):
        src = work / "main.cpp"
        src.write_text(as_body(code) if mode == "cpp-body" else code)
        if mode == "cpp-tu":
            p = run([CXX, *CXXFLAGS, "-c", str(src), "-o", "main.o"], work)
            return ok(p), p.stderr
        p = run([CXX, *CXXFLAGS, *SAN, "-pthread", str(src), "-o", "app"], work)
        if not ok(p):
            return False, p.stderr
        p = run(["./app"], work)
    elif mode in ("c-run", "c-tu"):
        src = work / "main.c"
        src.write_text(code)
        if mode == "c-tu":
            p = run([CC, *CFLAGS, "-c", str(src), "-o", "main.o"], work)
            return ok(p), p.stderr
        p = run([CC, *CFLAGS, *SAN, str(src), "-o", "app"], work)
        if not ok(p):
            return False, p.stderr
        p = run(["./app"], work)
    elif mode in ("nasm", "nasm-run"):
        src = work / "src.asm"
        src.write_text(code)
        p = run(["nasm", "-f", "elf64", str(src), "-o", "src.o"], work)
        if not ok(p) or mode == "nasm":
            return ok(p), p.stderr + p.stdout
        p = run(["ld", "-o", "app", "src.o"], work)
        if not ok(p):
            return False, p.stderr
        p = run(["./app"], work)
    elif mode == "gas-x64":
        src = work / "src.s"
        src.write_text(code + "\n")
        p = run(["as", "--64", "--fatal-warnings", str(src), "-o", "src.o"], work)
        return ok(p), p.stderr
    elif mode == "gas-a64":
        src = work / "src.s"
        src.write_text(code + "\n")
        p = run([CLANG, "--target=aarch64-linux-gnu", "-c", str(src), "-o", "src.o"], work)
        return ok(p), p.stderr
    else:
        return False, f"unknown mode {mode!r}"

    if not ok(p):
        return False, f"exit {p.returncode}\n{p.stdout}{p.stderr}"
    if expect is not None and p.stdout != expect:
        return False, f"stdout mismatch\nexpected: {expect!r}\nactual:   {p.stdout!r}"
    return True, ""


def main(argv: list[str]) -> int:
    keep = "--keep" in argv
    files = [Path(a) for a in argv if not a.startswith("--")]
    if not files:
        files = sorted((ROOT / "handbook").rglob("*.html"))
    total = failed = 0
    for page in files:
        source = page.read_text(encoding="utf-8")
        for n, m in enumerate(CARD.finditer(source)):
            attrs = dict(ATTR.findall(m.group("attrs")))
            mode = attrs.get("data-check")
            if not mode:
                continue
            total += 1
            if mode == "lab":
                target = page.parent / attrs.get("data-file", "")
                shown = text_of(m.group("code")).rstrip("\n")
                good = target.is_file() and target.read_text(encoding="utf-8").rstrip("\n") == shown
                label = f"{page.relative_to(ROOT) if page.is_absolute() else page}#{n} [lab] {attrs.get('data-file')}"
                print(("PASS " if good else "FAIL ") + label)
                if not good:
                    failed += 1
                    print("  page block differs from the file (or the file is missing)")
                continue
            code = text_of(m.group("code"))
            prelude = html.unescape(attrs.get("data-prelude", ""))
            if prelude:
                code = prelude.replace("\\n", "\n") + "\n" + code
            expect = attrs.get("data-expect")
            expect = html.unescape(expect).replace("\\n", "\n") if expect is not None else None
            work = Path(tempfile.mkdtemp(prefix="hb-"))
            try:
                good, log = check(mode, code, work, expect)
            except subprocess.TimeoutExpired:
                good, log = False, "timeout"
            finally:
                if not keep:
                    shutil.rmtree(work, ignore_errors=True)
            label = f"{page.relative_to(ROOT) if page.is_absolute() else page}#{n} [{mode}] {text_of(m.group('title'))}"
            print(("PASS " if good else "FAIL ") + label)
            if not good:
                failed += 1
                print("  " + log.strip().replace("\n", "\n  "))
    print(f"\n{total - failed}/{total} examples passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
