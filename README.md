<!-- tradeglot:header -->
<div align="center">

# Glot Examples

**Small, readable Glot indicators and strategies, checked against the grammar in CI.**

[![Status](https://img.shields.io/badge/status-in%20development-lightgrey)](#status)
[![License](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![Part of TradeGlot](https://img.shields.io/badge/part%20of-TradeGlot-0b1f3a)](https://github.com/tradeglot)

[Language spec](https://github.com/tradeglot/glot-spec) · [All repositories](https://github.com/tradeglot) · [tradeglot.com](https://tradeglot.com)

</div>
<!-- /tradeglot:header -->

Small, readable Glot programs: indicators you can put on a chart and strategies you can backtest. Each one is checked against the Glot grammar in CI and run against the Glot tools before it is merged. MIT licensed: copy them freely.

<a id="status"></a>

> **Status: in development.** Glot is not released yet, so you cannot run these yourself today. The language may still change before 1.0; the examples will follow it.

## Indicators

| File | Shows |
| --- | --- |
| [`ema-cross.glot`](indicators/ema-cross.glot) | Inputs, `ta.ema`, `crosses_over`, shape marks |
| [`rsi.glot`](indicators/rsi.glot) | A separate pane, levels as inputs |
| [`bollinger-bands.glot`](indicators/bollinger-bands.glot) | `ta.sma`, `ta.stdev`, filling between two plots |
| [`atr-channel.glot`](indicators/atr-channel.glot) | `ta.atr`, a function, handling `na` |
| [`macd.glot`](indicators/macd.glot) | A struct result (`Macd`: `line`, `signal`, `hist`), per-bar colors |

## Strategies

| File | Shows |
| --- | --- |
| [`sma-cross.glot`](strategies/sma-cross.glot) | `trade.buy` with `risk_pct` sizing and a stop, `trade.close` by id |
| [`donchian-breakout.glot`](strategies/donchian-breakout.glot) | Long and short entries, stop and target as distances, history with `[1]` |
| [`rsi-mean-reversion.glot`](strategies/rsi-mean-reversion.glot) | `equity_pct` sizing, exits on a level |

The strategies are teaching examples, not trading advice. On the synthetic data in this repository all three lose money; that is expected, and a backtest never shows what will happen next. Trading involves risk of loss.

## Data

[`data/synthetic-m15.csv`](data/synthetic-m15.csv) holds 1,200 bars of 15 minutes from a random walk. It is not market data and has no meaning beyond testing that the programs run (CC0).

## Check

```bash
python3 -m venv .venv && .venv/bin/pip install lark==1.3.1
.venv/bin/python scripts/check_examples.py                 # grammar
.venv/bin/python scripts/check_examples.py --glot glot     # also run each program
```

Contributions need a signed [CLA](CLA.md); see [CONTRIBUTING.md](CONTRIBUTING.md). Names and logos: [TRADEMARKS.md](TRADEMARKS.md).

<!-- tradeglot:footer -->
## Part of the Glot language project

Glot is a trading language by [TradeGlot](https://tradeglot.com) that brings Pine Script and MQL ideas into one deterministic, AI-friendly language. Everything here is in development and may change before 1.0.

<details>
<summary>All open repositories</summary>

| Area | Repository | What it is |
| --- | --- | --- |
| Language and standards | [glot-spec](https://github.com/tradeglot/glot-spec) | The language specification and grammar |
|  | [tgs](https://github.com/tradeglot/tgs) | TradeGlot Standards and conformance suites |
| Formats and protocols | [glot-engine-protocol](https://github.com/tradeglot/glot-engine-protocol) | Front end to engine protocol and TypeScript client |
|  | [glot-report-schema](https://github.com/tradeglot/glot-report-schema) | Backtest report format and validator |
|  | [glot-candle-format](https://github.com/tradeglot/glot-candle-format) | Market data format and Python library |
| Building blocks | [glot-charts](https://github.com/tradeglot/glot-charts) | Financial chart library for the web |
|  | [glot-extension-api](https://github.com/tradeglot/glot-extension-api) | API for Glot Studio extensions |
|  | [glot-extension-samples](https://github.com/tradeglot/glot-extension-samples) | Sample extensions |
| AI and learning | [glot-mcp](https://github.com/tradeglot/glot-mcp) | MCP server interface for AI assistants |
|  | [glot-skills](https://github.com/tradeglot/glot-skills) | Agent Skills for writing Glot |
|  | **glot-examples** (this repository) | Sample indicators and strategies |
|  | [vscode-glot](https://github.com/tradeglot/vscode-glot) | VS Code extension |

</details>
<!-- /tradeglot:footer -->
