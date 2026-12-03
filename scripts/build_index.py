#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Write the example index into README.md from each file's header.

  python3 scripts/build_index.py           # rewrite the index between the markers
  python3 scripts/build_index.py --check   # exit 1 if README.md is out of date
"""
from __future__ import annotations

import argparse
import sys

from examples_meta import ROOT, SECTIONS, example_files, read

README = ROOT / "README.md"
START, END = "<!-- index:start -->", "<!-- index:end -->"
GROUPS = (("indicators/", "Indicators"), ("strategies/", "Strategies"), ("experts", "Experts"))


def render() -> str:
    examples = [e for e in (read(p)[0] for p in example_files()) if e]
    out: list[str] = [START, "", f"{len(examples)} examples.", ""]
    for prefix, title in GROUPS:
        folders = [f for f in SECTIONS if f.startswith(prefix)]
        if prefix != "experts":
            out += [f"### {title}", ""]
        for folder in folders:
            rows = sorted((e for e in examples if e.path.parent.relative_to(ROOT).as_posix() == folder),
                          key=lambda e: (("Beginner", "Intermediate", "Advanced").index(e.level)
                                         if e.level in ("Beginner", "Intermediate", "Advanced") else 9, e.name))
            if not rows:
                continue
            heading = "###" if prefix == "experts" else "####"
            out += [f"{heading} {SECTIONS[folder]}", "",
                    "| Script | What it shows | Glot features | Level |", "| --- | --- | --- | --- |"]
            for e in rows:
                summary = e.summary.replace("|", "\\|")
                out.append(f"| [{e.name}]({e.rel}) | {summary} | {e.features} | {e.level} |")
            out.append("")
    out.append(END)
    return "\n".join(out)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    text = README.read_text(encoding="utf-8")
    if START not in text or END not in text:
        print(f"build_index: README.md has no {START} ... {END} markers")
        return 1
    head, rest = text.split(START, 1)
    tail = rest.split(END, 1)[1]
    new = head + render() + tail
    if a.check:
        if new != text:
            print("build_index: README.md index is out of date; run python3 scripts/build_index.py")
            return 1
        print("build_index: README.md index is current")
        return 0
    README.write_text(new, encoding="utf-8")
    print("build_index: README.md updated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
