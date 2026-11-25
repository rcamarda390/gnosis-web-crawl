---
title: "Declaration statements: ​default_qty_type​ and ​default_qty_value​ (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/declaration-statements
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Declaration statements: ​default_qty_type​ and ​default_qty_value​ (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-21.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-23.md
---

# Declaration statements

> Source: https://www.tradingview.com/pine-script-docs/language/declaration-statements · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Declaration statements: ​default_qty_type​ and ​default_qty_value​ (cont. 4).

## ​default_qty_type​ and ​default_qty_value​ (cont. 4)

```
//@version=6
// The `default_qty_*` arguments in this declaration statement specify that, by default, `strategy.entry()` and
// `strategy.order()` calls create orders for 20% of the available equity if they do not specify a `qty` argument.
strategy(
    "`default_qty_type` and `default_qty_value` demo",
    default_qty_type = strategy.percent_of_equity, default_qty_value = 20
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

## ​initial_capital​ and ​currency​

The initial_capital parameter of the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement specifies the default initial account balance for the strategy’s simulation, as a quantity of the account currency. It accepts a positive “int” or “float” argument. The default is 1000000. Users can change the strategy’s initial account balance by adjusting the “Initial capital” input in the script’s “Settings/Properties” tab.

The currency parameter specifies the strategy’s default account currency. It is the currency unit for the strategy’s initial capital and for the internal calculations in the simulation that express values as currency amounts (equity, profit and loss, commission, etc.). The parameter accepts a currency.* constant (e.g., [currency.USD](https://www.tradingview.com/pine-script-reference/v6/#const_currency.USD)) or a string representing a valid currency code, (e.g., "USD"). The default is [currency.NONE](https://www.tradingview.com/pine-script-reference/v6/#const_currency.NONE), which specifies that the strategy uses the same currency as that of the quoted prices on the chart. Users can change the strategy’s account currency via the input next to the “Initial capital” input in the “Settings/Properties” tab.

## ​initial_capital​ and ​currency​ (cont. 1)

If the specified account currency differs from the chart’s currency, the strategy converts monetary values in its calculations to express them in the account currency. However, the prices of the strategy’s orders remain expressed in the chart’s currency. To convert necessary monetary values to the account currency, the strategy typically uses the previous daily value of a corresponding currency pair as the conversion rate, or the value from a [spread](https://www.tradingview.com/support/solutions/43000502298-spread-charts-explained/) if no direct currency pair is available. See the [Currency](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) section of the [Strategies](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) page for more information.
