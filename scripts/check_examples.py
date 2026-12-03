#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Check every example program.

  python3 scripts/check_examples.py                  # every .glot file parses with the Glot grammar
  python3 scripts/check_examples.py --glot PATH      # also check, run or backtest it with that glot tool

The grammar and the EBNF-to-Lark translation come from vendor/glot-spec/ (a copy of the public
glot-spec repository). Needs `pip install lark`.
"""
from __future__ import annotations

import argparse
import importlib.util
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VENDOR = ROOT / "vendor" / "glot-spec"
DATA = ROOT / "data" / "synthetic-m15.csv"


def load_checker():
    spec = importlib.util.spec_from_file_location("check_grammar", VENDOR / "check_grammar.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def run_tool(glot: str, path: Path) -> str | None:
    kind = "strategy" if any(l.startswith("strategy ") for l in path.read_text().splitlines()) else "indicator"
    steps = [[glot, "check", str(path)]]
    if kind == "strategy":
        steps.append([glot, "backtest", str(path), "--data", str(DATA), "--no-costs", "--at", "0"])
    else:
        steps.append([glot, "run", str(path), "--data", str(DATA)])
    for cmd in steps:
        p = subprocess.run(cmd, capture_output=True, text=True)
        if p.returncode:
            return f"`{' '.join(cmd[1:2])}` failed: {(p.stderr or p.stdout).strip()[:300]}"
    return None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--glot", help="path to a glot tool; runs each example too")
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
    files = sorted(p for p in ROOT.rglob("*.glot") if "vendor" not in p.parts)
    failed = 0
    for f in files:
        rel = f.relative_to(ROOT)
        try:
            parser.parse(mod.preprocess(f.read_text(encoding="utf-8")))
        except LarkError as exc:
            failed += 1
            print(f"{rel}: does not parse: {str(exc).strip().splitlines()[0]}")
            continue
        if a.glot:
            problem = run_tool(a.glot, f)
            if problem:
                failed += 1
                print(f"{rel}: {problem}")
    print(f"check_examples: {len(files) - failed}/{len(files)} examples pass"
          + ("" if a.glot else " (grammar only)"))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
