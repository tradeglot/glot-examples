<!-- tradeglot:header -->
<div align="center">

# Glot Examples

**Readable Glot indicators, strategies and experts for the techniques traders use most, checked in CI.**

[![Status](https://img.shields.io/badge/status-in%20development-lightgrey)](#status)
[![License](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![Part of TradeGlot](https://img.shields.io/badge/part%20of-TradeGlot-0b1f3a)](https://github.com/tradeglot)

[Language spec](https://github.com/tradeglot/glot-spec) · [All repositories](https://github.com/tradeglot) · [tradeglot.com](https://tradeglot.com)

</div>
<!-- /tradeglot:header -->

A library of small, readable Glot programs: indicators you put on a chart, strategies you backtest bar by bar, and experts written in the event style of MetaTrader Expert Advisors. The set covers the kinds of scripts that are most common in public trading-script libraries: trend and momentum indicators, volatility bands, volume tools, price levels, market structure, session tools, multi-timeframe views, dashboards, breakout and mean-reversion strategies, and risk controls.

Every script is written from scratch for this repository from the published, well-known formula of its technique. No code or text is copied from other authors. MIT licensed: copy them freely.

<a id="status"></a>

> **Status: in development.** Glot is not released yet, so you cannot run these yourself today. The language may still change before 1.0; the examples will follow it.

> **Risk.** These are teaching examples, not trading advice and not a trading system. Backtests here run on synthetic data and say nothing about real markets; some show a profit and some a loss by chance alone. A backtest never shows what will happen next. Trading involves risk of loss, including more than you expect.

## Layout

| Folder | What is in it |
| --- | --- |
| [`indicators/`](indicators) | One subfolder per category: `trend`, `momentum`, `volatility`, `volume`, `levels`, `structure`, `sessions`, `multi-timeframe`, `dashboards` |
| [`strategies/`](strategies) | Bar-by-bar strategies: `trend`, `breakout`, `mean-reversion`, `risk-management` |
| [`experts/`](experts) | Event-driven programs with `on_init`, `on_bar` and `on_deinit` |
| [`data/`](data) | Synthetic bars to run the programs on |
| [`scripts/`](scripts) | Checks and the index builder |

Every file starts with the same header, which the index below is built from:

```
glot 0.3

/// One sentence on what the script shows.
/// A few lines on how it works.
///
/// Category: Trend
/// Level: Beginner | Intermediate | Advanced
/// Features: the Glot features it demonstrates
indicator "Name" (overlay = true)
```

Strategies and experts also say in the header that they are an example, not a recommendation, and that trading involves risk of loss. Every strategy has a stop and sizes by `risk_pct` or `equity_pct`, never by lots.

## Index

<!-- index:start -->

64 examples.

### Indicators

#### Trend

| Script | What it shows | Glot features | Level |
| --- | --- | --- | --- |
| [ADX and DMI](indicators/trend/adx-dmi.glot) | +DI and −DI show which side is pushing, ADX shows how strong the trend is regardless of direction. | ta.dmi struct result (plus, minus, adx), hline, bgcolor | Beginner |
| [EMA cross](indicators/trend/ema-cross.glot) | Two exponential moving averages and the bars where the fast one crosses the slow one. | inputs, ta.ema, crosses_over, plotshape | Beginner |
| [Hull moving average](indicators/trend/hull-moving-average.glot) | A fast, smooth average built from three weighted moving averages. | ta.wma of a computed series, per-bar colors | Beginner |
| [Moving average ribbon](indicators/trend/moving-average-ribbon.glot) | A ribbon of six exponential moving averages. | several ta.ema calls, fill with a per-bar color, color.with_alpha | Beginner |
| [Ichimoku cloud](indicators/trend/ichimoku-cloud.glot) | Conversion and base lines from mid-points of recent ranges, and a cloud projected forward. | a user function, plot offset into the future, fill with a per-bar color | Intermediate |
| [Kaufman adaptive moving average](indicators/trend/kaufman-adaptive-moving-average.glot) | Fast when price moves in a straight line, slow when it chops. | math.abs, a sum from ta.sma, a recursive average kept in var | Intermediate |
| [Least squares moving average](indicators/trend/least-squares-moving-average.glot) | The end point of a straight line fitted to the last N closes, with a channel one standard deviation wide. | a rolling linear regression from running averages, bar_index as a series | Intermediate |
| [Supertrend](indicators/trend/supertrend.glot) | An ATR band that follows price and flips sides when the close crosses it. | var state kept across bars, optional types with na, ??, conditional plots, plotshape | Intermediate |
| [Parabolic SAR](indicators/trend/parabolic-sar.glot) | Dots that trail price and speed up as the trend makes new extremes. | several var values updated together, if / else chains, plot style circles | Advanced |

#### Momentum

| Script | What it shows | Glot features | Level |
| --- | --- | --- | --- |
| [Awesome oscillator](indicators/momentum/awesome-oscillator.glot) | The gap between a 5-bar and a 34-bar average of the bar mid-point, drawn as columns. | hl2, plot style columns, comparing with the previous bar | Beginner |
| [Commodity Channel Index](indicators/momentum/commodity-channel-index.glot) | How far the typical price is from its average, measured in mean absolute deviations. | hlc3, ta.sma, ta.dev (mean absolute deviation), per-bar colors | Beginner |
| [MACD](indicators/momentum/macd.glot) | MACD line, signal line and histogram. | a struct result (line, signal, hist), per-bar colors | Beginner |
| [RSI levels](indicators/momentum/rsi.glot) | Relative Strength Index with overbought and oversold levels, in its own pane. | separate pane, levels as inputs, plotshape | Beginner |
| [Stochastic](indicators/momentum/stochastic.glot) | Where the close sits inside the high-low range of the last N bars, from 0 (at the low) to 100 (at the high). | ta.highest, ta.lowest, division that gives na on a flat range, fill between hlines | Beginner |
| [Williams %R](indicators/momentum/williams-percent-r.glot) | The close relative to the highest high of the last N bars, from 0 (at the high) to −100 (at the low). | ta.highest, ta.lowest, hline with a fill | Beginner |
| [Stochastic RSI](indicators/momentum/stochastic-rsi.glot) | The stochastic formula applied to RSI instead of price. | chaining indicators (ta.highest of a computed series), smoothing with ta.sma | Intermediate |
| [True strength index](indicators/momentum/true-strength-index.glot) | Price change smoothed twice by exponential averages, divided by the same smoothing of its absolute value. | double smoothing with ta.ema, a user function with a series parameter | Intermediate |
| [RSI divergence](indicators/momentum/rsi-divergence.glot) | Price makes a lower low while RSI makes a higher low (bullish), or price makes a higher high while RSI makes a lower high (bearish). | ta.pivotlow and ta.pivothigh on an indicator, var memory of the last swing, labels | Advanced |

#### Volatility

| Script | What it shows | Glot features | Level |
| --- | --- | --- | --- |
| [ATR channel](indicators/volatility/atr-channel.glot) | A channel around the close, sized by the Average True Range, and the bar range as a percent of it. | ta.atr, a user function, handling na | Beginner |
| [Bollinger %B and bandwidth](indicators/volatility/bollinger-bandwidth-percent-b.glot) | Two Bollinger readings in one pane: %B (where the close sits between the bands, 0 to 1) and bandwidth (band width as a percent of the middle line). | ratios of prices (unitless), several hlines | Beginner |
| [Bollinger Bands](indicators/volatility/bollinger-bands.glot) | A moving average with bands two standard deviations away. | ta.sma, ta.stdev, fill between two plots | Beginner |
| [Donchian channel](indicators/volatility/donchian-channel.glot) | The highest high and lowest low of the last N bars, and their middle. | ta.highest, ta.lowest, plot style step | Beginner |
| [Keltner channel](indicators/volatility/keltner-channel.glot) | An exponential moving average with bands a multiple of the Average True Range away. | ta.ema, ta.atr, price plus a distance, fill | Beginner |
| [Chandelier exit](indicators/volatility/chandelier-exit.glot) | A stop line hung a few ATRs below the highest high (for longs) or above the lowest low (for shorts). | var direction, history of the previous lines, conditional plots | Intermediate |
| [Historical volatility](indicators/volatility/historical-volatility.glot) | The standard deviation of log returns, scaled to a year and shown in percent. | math.log, math.sqrt, history with [1] | Intermediate |
| [Market phase](indicators/volatility/market-phase.glot) | Which way price drifts and whether its swings are widening or quiet. | math.sqrt, optional values, counters kept in var, background color, a table | Intermediate |
| [Volatility squeeze](indicators/volatility/volatility-squeeze.glot) | Marks bars where the Bollinger Bands sit inside the Keltner channel, a sign of unusually quiet trading that often comes before a larger move. | combining two band indicators, bool series, plotshape at a fixed level | Intermediate |

#### Volume

| Script | What it shows | Glot features | Level |
| --- | --- | --- | --- |
| [Accumulation/distribution](indicators/volume/accumulation-distribution.glot) | A running total of volume weighted by where each bar closes within its range. | ta.cum of a computed series, guarding a zero range | Beginner |
| [On-balance volume](indicators/volume/on-balance-volume.glot) | A running total that adds the bar's volume on an up close and subtracts it on a down close, with an average as a signal line. | ta.cum, nested ternaries, history with [1] | Beginner |
| [Relative volume](indicators/volume/relative-volume.glot) | Each bar's volume divided by its recent average. | ratios, columns colored by candle direction, plotshape on a condition | Beginner |
| [VWAP bands](indicators/volume/vwap-bands.glot) | Volume-weighted average price for each UTC day, with bands one and two volume-weighted standard deviations away. | ta.vwap struct result (basis, upper, lower), the mult argument, fill | Beginner |
| [Chaikin money flow](indicators/volume/chaikin-money-flow.glot) | Over the last N bars, how much volume traded with the close near the high versus near the low. | a close location value from 1 to −1, sums from ta.sma, columns | Intermediate |
| [Money flow index](indicators/volume/money-flow-index.glot) | A volume-weighted RSI. | sums over a window from ta.sma × length, division by zero giving na | Intermediate |

#### Levels

| Script | What it shows | Glot features | Level |
| --- | --- | --- | --- |
| [Pivot points](indicators/levels/pivot-points.glot) | Classic floor pivot points from the previous day's high, low and close: the pivot P and three resistance and support levels. | data.series D1, price arithmetic with distances, step lines | Beginner |
| [Previous day high and low](indicators/levels/previous-day-high-low.glot) | Previous day high, low and close (PDH, PDL, PDC) as step lines, from the daily bars of the same symbol. | data.series on a higher timeframe, struct fields .high .low .close | Beginner |
| [Swing highs and lows](indicators/levels/swing-high-low.glot) | A bar whose high (or low) is the extreme of `strength` bars on each side. | ta.pivothigh, ta.pivotlow, var levels, label.new at an earlier bar | Intermediate |
| [Fibonacci retracement](indicators/levels/fibonacci-retracement.glot) | Fibonacci retracement of the latest swing: levels at 23.6%, 38.2%, 50%, 61.8% and 78.6% between the last confirmed swing high and swing low, redrawn when a new swing forms. | arrays of ratios and lines, for loops, line.new and line.delete | Advanced |

#### Structure

| Script | What it shows | Glot features | Level |
| --- | --- | --- | --- |
| [Candlestick patterns](indicators/structure/candlestick-patterns.glot) | Engulfing (a body that covers the previous body), pin bars (a long wick at least twice the body) and inside bars (a range inside the previous range). | candle anatomy (body, wicks), bool series, plotshape with text | Beginner |
| [Fair value gaps](indicators/structure/fair-value-gap.glot) | Three-bar patterns where the first bar's high and the third bar's low do not overlap (bullish), or the first bar's low and the third bar's high do not (bearish). | history with [2], box.new with a fixed width into the future, an ATR filter | Intermediate |
| [Market structure (BOS and CHoCH)](indicators/structure/market-structure.glot) | Labels breaks of structure (BOS) and changes of character (CHoCH) at swing highs and lows. | pivots, var trend state, line.new and label.new inside branches, bgcolor | Intermediate |
| [Order blocks (simplified)](indicators/structure/order-blocks.glot) | The last opposite candle before a strong displacement candle. | candle bodies, history of open and close, boxes extended to the right | Intermediate |
| [ZigZag](indicators/structure/zigzag.glot) | Joins swing points with straight lines, ignoring moves smaller than a multiple of ATR. | var state machine, line.new and line.set_xy2 on a kept handle | Advanced |

#### Sessions

| Script | What it shows | Glot features | Level |
| --- | --- | --- | --- |
| [Trading hours filter](indicators/sessions/trading-hours-filter.glot) | Shades the bars inside a window of local hours in a chosen time zone, the same check a strategy uses to trade only in its session. | time.hour with a time zone, a string input, bgcolor | Beginner |
| [Opening range](indicators/sessions/opening-range.glot) | The high and low of the first bars after a chosen UTC hour, carried through the rest of the day, with marks where the close first breaks out of it. | counting bars with var, resetting state at a time of day, step plots | Intermediate |
| [Session boxes](indicators/sessions/session-boxes.glot) | Boxes around the Asian, London and New York sessions, each spanning that session's high and low as it builds. | time.hour, a stateless helper function, box.new and box setters on kept handles | Intermediate |

#### Multi-timeframe

| Script | What it shows | Glot features | Level |
| --- | --- | --- | --- |
| [Higher-timeframe trend](indicators/multi-timeframe/higher-timeframe-trend.glot) | An EMA computed on 1-hour and on 4-hour bars, shown on the chart. | data.series for two timeframes, ta.ema stepping on higher-timeframe bars, barcolor | Intermediate |
| [Multi-timeframe RSI](indicators/multi-timeframe/multi-timeframe-rsi.glot) | RSI on three timeframes in one pane: the chart, 1 hour and 4 hours. | data.series, ta.rsi on higher-timeframe closes, bgcolor | Intermediate |

#### Dashboards

| Script | What it shows | Glot features | Level |
| --- | --- | --- | --- |
| [Daily range stats](indicators/dashboards/daily-range-stats.glot) | Today's high-low range so far against the average daily range (ADR) of recent days, shown in a corner table and as ADR lines projected from today's open. | data.series D1, resetting var state at a new UTC day, table with str.format | Intermediate |
| [Trend dashboard](indicators/dashboards/trend-dashboard.glot) | A table in the chart corner with, for the chart, 1-hour, 4-hour and daily bars, whether the close is above its EMA and the RSI value. | table.new, table.cell, str.format, a helper that returns text, bar_state.is_last | Intermediate |

### Strategies

#### Trend

| Script | What it shows | Glot features | Level |
| --- | --- | --- | --- |
| [MACD with ADX filter](strategies/trend/macd-adx-filter.glot) | MACD crossovers, taken only while ADX shows a trend. | two struct results (ta.macd, ta.dmi), a filter, stop and target as distances | Beginner |
| [SMA cross](strategies/trend/sma-cross.glot) | Buys when the fast SMA crosses over the slow SMA and exits on the cross back. | trade.buy with risk_pct sizing and a stop, trade.close by id | Beginner |
| [EMA pullback](strategies/trend/ema-pullback.glot) | When the fast EMA is above the slow EMA, it buys the first close back above the fast EMA after price dipped below it. | a trend filter, crosses_over, a stop from ta.lowest, a target as a multiple of risk | Intermediate |
| [Supertrend flip](strategies/trend/supertrend-flip.glot) | Goes long when the Supertrend line flips up and short when it flips down, with the stop placed at the line itself. | Supertrend from the formula, level() stops, closing before reversing | Intermediate |

#### Breakout

| Script | What it shows | Glot features | Level |
| --- | --- | --- | --- |
| [Donchian breakout](strategies/breakout/donchian-breakout.glot) | Enters long on a close above the highest high of the last N bars, short on a close below the lowest low. | long and short entries, stop and target as distances, history with [1] | Beginner |
| [Opening range breakout](strategies/breakout/opening-range-breakout.glot) | After the first bars from a chosen UTC hour, buys a close above the range or sells a close below it, once per day. | time-of-day state, one trade per day, level() stops, trade.close_all at a time | Intermediate |
| [Squeeze breakout](strategies/breakout/squeeze-breakout.glot) | Waits for the Bollinger Bands to come back out of the Keltner channel after a squeeze, then trades in the direction of the close against the middle line. | a state change between bars (squeeze on, then off), history of a bool | Intermediate |

#### Mean reversion

| Script | What it shows | Glot features | Level |
| --- | --- | --- | --- |
| [Bollinger reversion](strategies/mean-reversion/bollinger-reversion.glot) | Buys when the close comes back inside the lower band and sells when it comes back inside the upper band, then exits at the middle line. | crosses_over a band, exits by id, position.side | Beginner |
| [RSI mean reversion](strategies/mean-reversion/rsi-mean-reversion.glot) | Buys when RSI leaves the oversold zone and closes when it reaches the middle. | equity_pct sizing, exit on a level | Beginner |
| [VWAP reversion](strategies/mean-reversion/vwap-reversion.glot) | When price closes below the lower band (two volume-weighted standard deviations under the day's VWAP) with RSI oversold, it buys and aims back at the VWAP. | ta.vwap bands, combining two conditions, exit on a moving level | Intermediate |

#### Risk management

| Script | What it shows | Glot features | Level |
| --- | --- | --- | --- |
| [Time exit](strategies/risk-management/time-exit.glot) | A trade that has not reached its target after N bars is closed, and no trade is kept past a daily cut-off hour. | position.bars_since_entry, time.hour, trade.close_all | Beginner |
| [ATR trailing exit](strategies/risk-management/atr-trailing-exit.glot) | Exits on a trailing line that follows price up by a few ATRs and never moves down. | a ratchet kept in var, position.size, exit on a bar close, plot of the trail | Intermediate |
| [Daily loss limit](strategies/risk-management/daily-loss-limit.glot) | A daily loss limit and a daily trade cap, the guard rails many prop-firm rules require. | account.equity, money arithmetic, counters reset each day | Intermediate |

### Experts

| Script | What it shows | Glot features | Level |
| --- | --- | --- | --- |
| [MA cross expert](experts/ma-cross-expert.glot) | The moving-average cross written as an expert (event-driven, like an MQL5 Expert Advisor) instead of a strategy: setup in on_init, the logic in on_bar for each closed 15-minute bar, and a closing step in on_deinit. | expert, on_init, on_bar(M15), on_deinit, program-level var, hedging account | Intermediate |
| [RSI band expert](experts/rsi-band-expert.glot) | An RSI expert on a hedging account: each signal opens its own position with its own id, so a long and a short can be open together. | expert, hedging positions closed by id, crosses with a constant level | Intermediate |

<!-- index:end -->

## Data

[`data/synthetic-m15.csv`](data/synthetic-m15.csv) holds 1,200 bars of 15 minutes from a random walk. It is not market data and has no meaning beyond testing that the programs run (CC0).

## Check

```bash
python3 -m venv .venv && .venv/bin/pip install lark==1.3.1
.venv/bin/python scripts/check_examples.py                 # header rules and grammar
.venv/bin/python scripts/check_examples.py --glot glot     # also run each program with the Glot tools
python3 scripts/build_index.py                             # rewrite the index above after adding a file
```

CI checks the header and the grammar of every file and that the index is current. It also runs every program on the Glot engine when the engine is available to the workflow.

Contributions need a signed [CLA](CLA.md); see [CONTRIBUTING.md](CONTRIBUTING.md). Names and logos: [TRADEMARKS.md](TRADEMARKS.md).

<!-- tradeglot:footer -->
## Part of the Glot language project

Glot is the trading language of [TradeGlot](https://tradeglot.com), the platform that connects traders' accounts, code and AI tools in one place. Glot brings Pine Script and MQL ideas into one deterministic, AI-friendly language; try it in [Glot Studio (Beta)](https://studio-preview.tradeglot.com/). Everything here is in development and may change before 1.0.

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
|  | [glot-studio](https://github.com/tradeglot/glot-studio) | Open web IDE for Glot |
|  | [glot-sdk](https://github.com/tradeglot/glot-sdk) | TypeScript, Python and Go SDKs |
| AI and learning | [glot-mcp](https://github.com/tradeglot/glot-mcp) | MCP server interface for AI assistants |
|  | [mcp-hub](https://github.com/tradeglot/mcp-hub) | Hosted TradeGlot MCP server: setup and tools |
|  | [glot-skills](https://github.com/tradeglot/glot-skills) | Agent Skills for writing Glot |
|  | **glot-examples** (this repository) | Sample indicators and strategies |
|  | [vscode-glot](https://github.com/tradeglot/vscode-glot) | VS Code extension |

</details>
<!-- /tradeglot:footer -->
