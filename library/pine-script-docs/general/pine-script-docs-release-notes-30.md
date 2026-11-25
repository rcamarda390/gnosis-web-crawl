---
title: "Release notes: May 2022 (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: May 2022 (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-29.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-31.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: May 2022 (cont. 1).

## May 2022 (cont. 1)

New functions were added:
- [syminfo.prefix()](https://www.tradingview.com/pine-script-reference/v5/#fun_syminfo.prefix) - returns the exchange prefix of the symbol passed to it, e.g. “NASDAQ” for “NASDAQ:AAPL”.
- [syminfo.ticker()](https://www.tradingview.com/pine-script-reference/v5/#fun_syminfo.ticker) - returns the ticker of the symbol passed to it without the exchange prefix, e.g. “AAPL” for “NASDAQ:AAPL”.
- [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v5/#fun_request.security_lower_tf) - requests data from a lower timeframe than the chart's.

Added use_bar_magnifier parameter for the [strategy()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy) function. When true, the [Broker Emulator](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) uses lower timeframe data during history backtesting to achieve more realistic results.

Fixed behaviour of [strategy.exit()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.exit) function when stop loss triggered at prices outside the bars price range.

## May 2022 (cont. 2)

Added new comment and alert message parameters for the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy.exit) function:
- comment_profit - additional notes on the order if the exit was triggered by crossing profit or limit specifically.
- comment_loss - additional notes on the order if the exit was triggered by crossing stop or loss specifically.
- comment_trailing - additional notes on the order if the exit was triggered by crossing trail_offset specifically.
- alert_profit - text that will replace the '{{strategy.order.alert_message}}' placeholder if the exit was triggered by crossing profit or limit specifically.
- alert_loss - text that will replace the '{{strategy.order.alert_message}}' placeholder if the exit was triggered by crossing stop or loss specifically.
- alert_trailing - text that will replace the '{{strategy.order.alert_message}}' placeholder if the exit was triggered by crossing trail_offset specifically.

## April 2022

Added the display parameter to the following functions: [barcolor](https://www.tradingview.com/pine-script-reference/v5/#fun_barcolor), [bgcolor](https://www.tradingview.com/pine-script-reference/v5/#fun_bgcolor), [fill](https://www.tradingview.com/pine-script-reference/v5/#fun_fill), [hline](https://www.tradingview.com/pine-script-reference/v5/#fun_hline).

A new function was added:
- [request.economic()](https://www.tradingview.com/pine-script-reference/v5/#fun_request.economic) - Economic data includes information such as the state of a country's economy or of a particular industry.

New built-in variables were added:
- [strategy.max_runup](https://www.tradingview.com/pine-script-reference/v5/#var_strategy.max_runup) - Returns the maximum equity run-up value for the whole trading interval.
- [syminfo.volumetype](https://www.tradingview.com/pine-script-reference/v5/#var_syminfo.volumetype) - Returns the volume type of the current symbol.
- [chart.is_heikinashi](https://www.tradingview.com/pine-script-reference/v5/#var_chart.is_heikinashi) - Returns true if the chart type is Heikin Ashi, false otherwise.
- [chart.is_kagi](https://www.tradingview.com/pine-script-reference/v5/#var_chart.is_kagi) - Returns true if the chart type is Kagi, false otherwise.
- [chart.is_linebreak](https://www.tradingview.com/pine-script-reference/v5/#var_chart.is_linebreak) - Returns true if the chart type is Line break, false otherwise.
- [chart.is_pnf](https://www.tradingview.com/pine-script-reference/v5/#var_chart.is_pnf) - Returns true if the chart type is Point & figure, false otherwise.
- [chart.is_range](https://www.tradingview.com/pine-script-reference/v5/#var_chart.is_range) - Returns true if the chart type is Range, false otherwise.
- [chart.is_renko](https://www.tradingview.com/pine-script-reference/v5/#var_chart.is_renko) - Returns true if the chart type is Renko, false otherwise.
