#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Check every example program.

  python3 scripts/check_examples.py                  # header rules and the Glot grammar
  python3 scripts/check_examples.py --glot PATH      # also check, run or backtest it with that glot tool
  python3 scripts/check_examples.py --only supertrend --glot PATH   # files whose path contains a word

The grammar and the EBNF-to-Lark translation come from vendor/glot-spec/ (a copy of the public
glot-spec repository). Header rules: scripts/examples_meta.py. Needs `pip install lark`.
"""
from __future__ import annotations

import argparse
import importlib.util
import subprocess
import sys
from pathlib import Path

from examples_meta import ROOT, example_files, read

VENDOR = ROOT / "vendor" / "glot-spec"
DATA = ROOT / "data" / "synthetic-m15.csv"


def load_checker():
    spec = importlib.util.spec_from_file_location("check_grammar", VENDOR / "check_grammar.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def run_tool(glot: str, path: Path, kind: str) -> str | None:
    steps = [[glot, "check", str(path)]]
    if kind in ("strategy", "expert"):
        steps.append([glot, "backtest", str(path), "--data", str(DATA), "--no-costs", "--at", "0"])
    else:
        steps.append([glot, "run", str(path), "--data", str(DATA)])
    for cmd in steps:
        p = subprocess.run(cmd, capture_output=True, text=True)
        if p.returncode:
            return f"`{cmd[1]}` failed: {(p.stderr or p.stdout).strip()[:300]}"
    return None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--glot", help="path to a glot tool; runs each example too")
    ap.add_argument("--only", help="check only files whose path contains this text")
    a = ap.parse_args()
    try:
        from lark import Lark
        from lark.exceptions import LarkError
    except ImportError:
        print("check_examples: lark not installed (pip install lark)")
        return 1
    mod = load_checker()
    grammar = mod.ebnf_to_lark((VENDOR / "grammar.ebnf").read_text(encoding="utf-8"))
    parser = Lark(grammar, start="file", parser="earley", lexer="dynamic", ambiguity="resolve")
    files = [f for f in example_files() if not a.only or a.only in f.as_posix()]
    failed = 0
    for f in files:
        rel = f.relative_to(ROOT)
        example, problems = read(f)
        try:
            parser.parse(mod.preprocess(f.read_text(encoding="utf-8")))
        except LarkError as exc:
            problems.append(f"does not parse: {str(exc).strip().splitlines()[0]}")
        if a.glot and example and not problems:
            problem = run_tool(a.glot, f, example.kind)
            if problem:
                problems.append(problem)
        if problems:
            failed += 1
            for p in problems:
                print(f"{rel}: {p}")
    print(f"check_examples: {len(files) - failed}/{len(files)} examples pass"
          + ("" if a.glot else " (header and grammar only)"))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
