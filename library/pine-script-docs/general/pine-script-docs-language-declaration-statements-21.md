---
title: "Declaration statements: ​default_qty_type​ and ​default_qty_value​ (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/declaration-statements
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Declaration statements: ​default_qty_type​ and ​default_qty_value​ (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-20.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-22.md
---

# Declaration statements

> Source: https://www.tradingview.com/pine-script-docs/language/declaration-statements · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Declaration statements: ​default_qty_type​ and ​default_qty_value​ (cont. 2).

## ​default_qty_type​ and ​default_qty_value​ (cont. 2)

The following example demonstrates how different default order sizes can affect a strategy’s entry orders. The script below uses a [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) call, without a qty argument, to place a long [market order](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) when the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) and [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume) values are rising over a specified number of bars, then uses a [strategy.close_all()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close_all) call to close the open position when the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) value is falling while the [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume) value is rising. It also plots the value of the [strategy.position_size](https://www.tradingview.com/pine-script-reference/v6/#var_strategy.position_size) variable in a separate pane to visualize the size of each open position.

The [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) statement in this example includes the arguments default_qty_type = strategy.fixed and default_qty_value = 20, which set the strategy’s default order size to 20 contracts/shares/lots/units. As shown by the trade markers and the plot on our “NYSE:UBER” chart below, each order from the [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) command consistently opens a 20-share trade:

## ​default_qty_type​ and ​default_qty_value​ (cont. 3)

```
//@version=6
// The `default_qty_*` arguments in this declaration statement specify that, by default, `strategy.entry()` and
// `strategy.order()` calls create orders for 20 contracts/shares/lots/units if they do not specify a `qty` argument.
strategy(
    "`default_qty_type` and `default_qty_value` demo",
    default_qty_type = strategy.fixed, default_qty_value = 20
)

//@variable The number of bars for the `ta.rising()` and `ta.falling()` calculations.
int lengthInput = input.int(2, "Length", minval = 1, display = display.none)

// Determine if the `close` series is rising or falling over `lengthInput` bars, and if the `volume` series is rising.
bool risingClose  = ta.rising(close,  lengthInput)
bool fallingClose = ta.falling(close, lengthInput)
bool risingVolume = ta.rising(volume, lengthInput)

if risingVolume
    switch
        // Place a long market order if the `close` and `volume` values are both rising.
        risingClose  => strategy.entry("Long entry", strategy.long)
        // Place an order to close the position if the `close` value is falling while the `volume` value is rising.
        fallingClose => strategy.close_all()

// Plot the size of the current position. The plotted value is 0 if a position is not open.
plot(strategy.position_size, "Position size", style = plot.style_area)
```

If we edit the declaration statement to use the argument default_qty_type = strategy.percent_of_equity, the strategy sets the default size of each entry order to allocate 20% of its current available equity instead of the amount required to purchase 20 shares. Now, the trade markers and plot show varying sizes, because the number of shares that corresponds to the default order size varies with both the strategy’s available equity and the current market price:
