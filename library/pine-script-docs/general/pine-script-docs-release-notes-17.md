---
title: "Release notes: November 2024 (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: November 2024 (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-16.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-18.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: November 2024 (cont. 3).

## November 2024 (cont. 3)

- The [array.get()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.get), [array.set()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.set), [array.insert()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.insert), and [array.remove()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.remove) functions now support negative index arguments to reference elements starting from the end of an [array](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md). For instance, the call array.get(myArray, -2) retrieves the second to last element in myArray, which is equivalent to array.get(myArray, array.size(myArray) - 2).
- The new [syminfo.mincontract](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.mincontract) variable holds a value representing the smallest number of contracts/shares/lots/units required to trade the current symbol, as set by the exchange.
- Two new variables, [syminfo.main_tickerid](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.main_tickerid) and [timeframe.main_period](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.main_period), reference the ticker ID and timeframe from the script’s main context, even if the script uses them in the expression argument of a request.*() call. Here, “main context” refers to the current chart’s symbol and timeframe, unless the script is an [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) that includes symbol or timeframe arguments in its declaration statement.

## October 2024

We’ve added an optional behind_chart parameter to the [indicator()](https://www.tradingview.com/pine-script-reference/v5/#fun_indicator) and [strategy()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy) functions. This parameter specifies where plots and drawings appear relative to the main chart display when the overlay parameter is true. If behind_chart is true, the script’s visuals appear behind the chart display. If false, they appear in front of the chart display. The default is true.

## August 2024

The [ticker.new()](https://www.tradingview.com/pine-script-reference/v5/#fun_ticker.new) and [ticker.modify()](https://www.tradingview.com/pine-script-reference/v5/#fun_ticker.modify) functions feature two new parameters: settlement_as_close and backadjustment. Users can specify whether these parameters are on, off, or set to inherit the symbol’s default settings. These settings only affect the data from futures symbols with these options available on their charts. They have no effect on other symbols.
-

The backadjustment parameter specifies whether past contract data on continuous futures symbols is back-adjusted. Its possible values are: [backadjustment.on](https://www.tradingview.com/pine-script-reference/v5/#const_backadjustment.on), [backadjustment.off](https://www.tradingview.com/pine-script-reference/v5/#const_backadjustment.off), or [backadjustment.inherit](https://www.tradingview.com/pine-script-reference/v5/#const_backadjustment.inherit).
-

The settlement_as_close parameter specifies whether a futures symbol’s [close](https://www.tradingview.com/pine-script-reference/v5/#var_close) value represents the actual closing price or the settlement price on “1D” and higher timeframes. Its possible values are: [settlement_as_close.on](https://www.tradingview.com/pine-script-reference/v5/#const_settlement_as_close.on), [settlement_as_close.off](https://www.tradingview.com/pine-script-reference/v5/#const_settlement_as_close.off), or [settlement_as_close.inherit](https://www.tradingview.com/pine-script-reference/v5/#const_settlement_as_close.inherit).

The Sharpe and Sortino ratios in the Strategy Tester module have updated calculations. Previously, the ratios used strategy returns over monthly periods if the trading range was three or more months and daily periods if the range was three or more days but less than three months. Both ratios now always use monthly periods for consistency.
