# SPDX-License-Identifier: Apache-2.0
"""Read the header of every example program.

Every example starts with:

    glot 0.3

    /// What the script shows; the first sentence is the README "What it shows" column.
    /// More description lines.
    ///
    /// Category: Trend
    /// Level: Beginner | Intermediate | Advanced
    /// Features: the Glot features it demonstrates
    indicator "Name" (...)        // or strategy / expert

Strategies and experts also say in the header that they are an example, not a
recommendation, and that trading involves risk of loss.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEVELS = ("Beginner", "Intermediate", "Advanced")
# Folder -> category name; the order here is the order of the README index.
SECTIONS = {
    "indicators/trend": "Trend",
    "indicators/momentum": "Momentum",
    "indicators/volatility": "Volatility",
    "indicators/volume": "Volume",
    "indicators/levels": "Levels",
    "indicators/structure": "Structure",
    "indicators/sessions": "Sessions",
    "indicators/multi-timeframe": "Multi-timeframe",
    "indicators/dashboards": "Dashboards",
    "strategies/trend": "Trend",
    "strategies/breakout": "Breakout",
    "strategies/mean-reversion": "Mean reversion",
    "strategies/risk-management": "Risk management",
    "experts": "Experts",
}
DECL = re.compile(r'^(indicator|strategy|expert) "([^"]+)"')
RISK = ("not a recommendation", "risk of loss")


@dataclass
class Example:
    path: Path
    kind: str
    name: str
    summary: str
    category: str
    level: str
    features: str
    header: str

    @property
    def rel(self) -> str:
        return self.path.relative_to(ROOT).as_posix()


def first_sentence(text: list[str]) -> str:
    """The first sentence of the description, without a leading "Name: " label."""
    para = []
    for t in text:
        if not t:
            break
        para.append(t)
    joined = " ".join(para)
    end = joined.find(". ")
    sentence = joined if end < 0 else joined[: end + 1]
    label, sep, rest = sentence.partition(": ")
    if sep and len(label.split()) <= 5 and rest:
        sentence = rest[0].upper() + rest[1:]
    return sentence


def example_files() -> list[Path]:
    # Only the example folders: CI checks the engine out inside the repository, and its own
    # test programs must not count as examples.
    tops = ("indicators", "strategies", "experts")
    return sorted(p for top in tops if (ROOT / top).is_dir() for p in (ROOT / top).rglob("*.glot"))


def read(path: Path) -> tuple[Example | None, list[str]]:
    """Parse the header; return the example and a list of problems."""
    lines = path.read_text(encoding="utf-8").splitlines()
    problems: list[str] = []
    if not lines or lines[0].strip() != "glot 0.3":
        problems.append("first line must be `glot 0.3`")
    docs: list[str] = []
    kind = name = ""
    for line in lines[1:]:
        if line.startswith("///"):
            docs.append(line[3:].strip())
        elif m := DECL.match(line):
            kind, name = m.group(1), m.group(2)
            break
        elif line.strip():
            problems.append(f"unexpected line before the program declaration: {line.strip()[:40]}")
            break
    if not kind:
        problems.append("no indicator, strategy or expert declaration after the header")
        return None, problems
    fields = {k: v for k, v in (d.split(": ", 1) for d in docs if re.match(r"^(Category|Level|Features): ", d))}
    text = [d for d in docs if not re.match(r"^(Category|Level|Features): ", d)]
    for key in ("Category", "Level", "Features"):
        if key not in fields:
            problems.append(f"header has no `/// {key}:` line")
    if fields.get("Level") and fields["Level"] not in LEVELS:
        problems.append(f"Level must be one of {', '.join(LEVELS)}")
    if not text or not text[0]:
        problems.append("the first `///` line must say what the script shows")
    header = " ".join(text).lower()
    if kind in ("strategy", "expert") and not all(r in header for r in RISK):
        problems.append("strategies and experts must say they are not a recommendation and that trading involves risk of loss")
    folder = path.parent.relative_to(ROOT).as_posix()
    expected = SECTIONS.get(folder)
    if expected is None:
        problems.append(f"folder `{folder}` is not a known category (scripts/examples_meta.py SECTIONS)")
    elif fields.get("Category") != expected:
        problems.append(f"Category must be `{expected}` in `{folder}`")
    want_kind = {"indicators": "indicator", "strategies": "strategy", "experts": "expert"}.get(folder.split("/")[0])
    if want_kind and kind != want_kind:
        problems.append(f"files under `{folder.split('/')[0]}/` must be a {want_kind}")
    ex = Example(path, kind, name, first_sentence(text), fields.get("Category", ""),
                 fields.get("Level", ""), fields.get("Features", ""), header)
    return ex, problems
