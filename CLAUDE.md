# glot-examples: rules for AI agents and developers

Sample Glot indicators and strategies (MIT), with synthetic data to run them on.

## Commands
| Task | Command |
| --- | --- |
| Check before reporting done | `just check` (grammar, repository checks) |
| Run every example with the Glot tools | `.venv/bin/python scripts/check_examples.py --glot path/to/glot` |
| Refresh the vendored grammar | `scripts/sync-spec.sh ../glot-spec` |
| Setup | `python3 -m venv .venv && .venv/bin/pip install lark==1.3.1` |

## Layout
| Path | Responsibility |
| --- | --- |
| `indicators/`, `strategies/` | One program per file, starting with `glot 0.3` and a `///` summary |
| `data/` | Synthetic bars (not market data) |
| `vendor/glot-spec/` | Copy of the grammar and its checker; never edit by hand |

## Rules
- Every example parses with the grammar, and runs with the current Glot tools before merge (`--glot`).
- Strategies always have a stop, prefer `risk_pct` or `equity_pct` sizing (never `lots`), and say they are examples, not advice.
- Never present a backtest result as a promise; README mentions the risk.
- Language reference: the public glot-spec repository. Do not use features the spec does not define.
- Public repository rules: no internal paths, records or plan details (`python3 scripts/check_public.py`).
- Docs, comments and commits in US English.
