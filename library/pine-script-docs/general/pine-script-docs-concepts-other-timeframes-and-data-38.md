---
title: "Other timeframes and data: Custom contexts (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: Custom contexts (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-37.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-39.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: Custom contexts (cont. 4).

## Custom contexts (cont. 4)

```
//@version=6
indicator("Custom contexts demo 2", "Inherited adjustment")

//@variable The symbol to request data from.
string symbolInput = input.symbol("NYSE:PFE", "Symbol")

//@variable A custom ticker ID representing the chart's symbol with the dividend adjustment modifier.
string adjustedTickerID = ticker.modify(syminfo.tickerid, adjustment = adjustment.dividends)
//@variable A custom ticker ID representing the `symbolInput` with modifiers inherited from the `adjustedTickerID`.
string inheritedTickerID = ticker.inherit(adjustedTickerID, symbolInput)

// Request prices using the `symbolInput`.
[o1, h1, l1, c1] = request.security(symbolInput, timeframe.period, [open, high, low, close])
// Request prices using the `inheritedTickerID`.
[o2, h2, l2, c2] = request.security(inheritedTickerID, timeframe.period, [open, high, low, close])

//@variable The color of the candles that use the `inheritedTickerID` prices.
color candleColor = c2 > o2 ? color.teal : color.maroon

// Plot the `symbol` prices.
plotcandle(o1, h1, l1, c1, "Symbol", color.gray, color.gray, bordercolor = color.gray)
// Plot the `inheritedTickerID` prices.
plotcandle(o2, h2, l2, c2, "Symbol With Modifiers", candleColor)
// Highlight the background when `c1` is different from `c2`.
bgcolor(c1 != c2 ? color.new(color.orange, 80) : na)
```

Note that:
- Since the adjustedTickerID represents a modified form of the [syminfo.tickerid](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.tickerid), if we modify the chart’s context in other ways, such as changing the chart type or enabling extended trading hours in the chart’s settings, those modifiers will also apply to the adjustedTickerID and inheritedTickerID. However, they will not apply to the symbolInput since it represents a standard ticker ID.

## Custom contexts (cont. 5)

Another frequent use case for requesting custom contexts is retrieving data that uses [non-standard chart](by-subject/pine-script-docs/general/pine-script-docs-concepts-non-standard-charts-data.md) calculations. For example, suppose we want to use [Renko](https://www.tradingview.com/support/solutions/43000502284-renko-charts/) price values to calculate trade signals in a [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) script. If we simply change the chart type to “Renko” to get the prices, the [strategy](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) will also simulate its trades based on those synthetic prices, producing [misleading results](https://www.tradingview.com/support/solutions/43000481029/):

```
//@version=6
strategy(
     "Custom contexts demo 3", "Renko strategy", true, default_qty_type = strategy.percent_of_equity,
     default_qty_value = 2, initial_capital = 50000, slippage = 2,
     commission_type = strategy.commission.cash_per_contract, commission_value = 1, margin_long = 100,
     margin_short = 100
 )

//@variable When `true`, the strategy places a long market order.
bool longEntry = ta.crossover(close, open)
//@variable When `true`, the strategy places a short market order.
bool shortEntry = ta.crossunder(close, open)

if longEntry
    strategy.entry("Long Entry", strategy.long)
if shortEntry
    strategy.entry("Short Entry", strategy.short)
```

To ensure our strategy shows results based on actual prices, we can create a Renko ticker ID using [ticker.renko()](https://www.tradingview.com/pine-script-reference/v6/#fun_ticker.renko) while keeping the chart on a standard type, allowing the script to request and use [Renko](https://www.tradingview.com/support/solutions/43000502284-renko-charts/) prices to calculate its signals without calculating the strategy results on them:
