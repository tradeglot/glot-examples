# glot-examples: rules for AI agents and developers

Sample Glot indicators, strategies and experts (MIT), with synthetic data to run them on.

## Commands
| Task | Command |
| --- | --- |
| Check before reporting done | `just check` (headers, grammar, README index, repository checks) |
| Run every example with the Glot tools | `just engine path/to/glot` (one file: add `--only NAME` to `scripts/check_examples.py`) |
| Rebuild the README index after adding a file | `python3 scripts/build_index.py` |
| Refresh the vendored grammar | `scripts/sync-spec.sh ../glot-spec` |
| Setup | `python3 -m venv .venv && .venv/bin/pip install lark==1.3.1` |

## Layout
| Path | Responsibility |
| --- | --- |
| `indicators/<category>/`, `strategies/<category>/`, `experts/` | One program per file; categories are listed in `scripts/examples_meta.py` `SECTIONS` |
| `scripts/examples_meta.py` | The header rules (`///` summary, `Category`, `Level`, `Features`, risk sentence) |
| `scripts/build_index.py` | Writes the README index from the headers |
| `data/` | Synthetic bars (not market data) |
| `vendor/glot-spec/` | Copy of the grammar and its checker; never edit by hand |

## Rules
- Every example parses with the grammar, and runs with the current Glot tools before merge (`--glot`).
- Write each technique from its public formula; never copy or translate another author's code or text unless its license allows it and the attribution is kept.
- Strategies always have a stop, prefer `risk_pct` or `equity_pct` sizing (never `lots`), and say they are examples, not advice.
- Never present a backtest result as a promise; README mentions the risk.
- Language reference: the public glot-spec repository. Do not use features the spec does not define; if the tools cannot run a spec feature yet, leave the example out instead of working around it.
- Public repository rules: no internal paths, records or plan details (`python3 scripts/check_public.py`).
- Docs, comments and commits in US English.
