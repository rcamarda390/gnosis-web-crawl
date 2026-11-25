---
title: "Release notes: June 2024"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: June 2024."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-17.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-19.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: June 2024.

## June 2024

We've added a new parameter to the [box.new()](https://www.tradingview.com/pine-script-reference/v5/#fun_box.new), [label.new()](https://www.tradingview.com/pine-script-reference/v5/#fun_label.new), [line.new()](https://www.tradingview.com/pine-script-reference/v5/#fun_line.new), [polyline.new()](https://www.tradingview.com/pine-script-reference/v5/#fun_polyline.new), and [table.new()](https://www.tradingview.com/pine-script-reference/v5/#fun_table.new) functions:
- force_overlay - If true, the drawing will display on the main chart pane, even when the script occupies a separate pane. Optional. The default is false.

#### Pine Script Enums

Enums, also known as enumerations, enumerated types, or [enum types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), are unique data types with all possible values declared by the programmer. They can help programmers maintain more strict control over the values allowed by variables, conditional expressions, and [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), and they enable convenient dropdown input creation with the new [input.enum()](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) function. See our User Manual's [Enums](by-subject/pine-script-docs/general/pine-script-docs-language-enums.md) page to learn more about these new types and how to use them.

## May 2024

We've added an optional calc_bars_count parameter to the [indicator()](https://www.tradingview.com/pine-script-reference/v5/#fun_indicator), [strategy()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy), [request.security()](https://www.tradingview.com/pine-script-reference/v5/#fun_request.security), [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v5/#fun_request.security_lower_tf), and [request.seed()](https://www.tradingview.com/pine-script-reference/v5/#fun_request.seed) functions that allows users to limit the number of recent historical bars a script or data request can execute across. When a script's [indicator()](https://www.tradingview.com/pine-script-reference/v5/#fun_indicator) or [strategy()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy) declaration statement includes a calc_bars_count argument, its “Settings/Inputs” tab will include a “Calculated bars” input in the “Calculation” section. The default value in all these functions is 0, which signifies that the script or request executes across all the available data.

## May 2024 (cont. 1)

The strategy.* namespace features several new built-in variables:
- [strategy.avg_trade](https://www.tradingview.com/pine-script-reference/v5/#var_strategy.avg_trade) - Returns the average amount of money gained or lost per trade. Calculated as the sum of all profits and losses divided by the number of closed trades.
- [strategy.avg_trade_percent](https://www.tradingview.com/pine-script-reference/v5/#var_strategy.avg_trade_percent) - Returns the average percentage gain or loss per trade. Calculated as the sum of all profit and loss percentages divided by the number of closed trades.
- [strategy.avg_winning_trade](https://www.tradingview.com/pine-script-reference/v5/#var_strategy.avg_winning_trade) - Returns the average amount of money gained per winning trade. Calculated as the sum of profits divided by the number of winning trades.
- [strategy.avg_winning_trade_percent](https://www.tradingview.com/pine-script-reference/v5/#var_strategy.avg_winning_trade_percent) - Returns the average percentage gain per winning trade. Calculated as the sum of profit percentages divided by the number of winning trades.
- [strategy.avg_losing_trade](https://www.tradingview.com/pine-script-reference/v5/#var_strategy.avg_losing_trade) - Returns the average amount of money lost per losing trade. Calculated as the sum of losses divided by the number of losing trades.
- [strategy.avg_losing_trade_percent](https://www.tradingview.com/pine-script-reference/v5/#var_strategy.avg_losing_trade_percent) - Returns the average percentage loss per losing trade. Calculated as the sum of loss percentages divided by the number of losing trades.

#### Pine Profiler
