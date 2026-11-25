---
title: "Strategies: Commission (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: Commission (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-53.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-55.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: Commission (cont. 1).

## Commission (cont. 1)

```
//@version=6
// This declaration statement's `default_qty_*` arguments specify that `strategy.entry()` calls create orders
// with 2% of the available equity by default.
// It does not specify `commission_*` arguments, so this strategy applies no commission by default.
strategy(
    "Commission demo", overlay = true, default_qty_value = 2, default_qty_type = strategy.percent_of_equity
)

//@variable The number of bars for the `ta.highest()` and `ta.lowest()` calculations.
int lengthInput = input.int(10, "Length", minval = 1)

// Determine the highest and lowest `close` values over `lengthInput` bars.
float highest = ta.highest(close, lengthInput)
float lowest  = ta.lowest(close, lengthInput)

switch close
	// Place a long market order if the current `close` value is equal to the `highest` value.
    highest => strategy.entry("Long", strategy.long)
	// Place an order to close the position if the `close` value is equal to the `lowest` value.
    lowest  => strategy.close("Long")

// Plot the calculated `highest` and `lowest` series across the bars for reference.
plot(highest, "Highest close", color.new(color.lime, 50), 2)
plot(lowest,  "Lowest close",  color.new(color.red, 50),  2)
```

Note that:
- The [default_qty_type and default_qty_value](by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md) arguments in the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) statement set the strategy’s default order type and size. This default order size applies only to orders from [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) and [strategy.order()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.order) calls that do not include a qty argument. See the [Position sizing](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) section above for more information.

## Commission (cont. 2)

For our daily “NASDAQ:AAPL” chart above, the results in the [strategy report](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) show that the strategy had a positive equity growth of 18.67% over the testing range. However, these backtesting results do not account for any fees that the broker/exchange may charge.

Let’s see what happens to these results when we add commission to every trade in the strategy simulation. In the example below, we modified the previous script to include the arguments commission_type = strategy.commission.percent and commission_value = 1 in the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement. With this change, the broker emulator now applies a commission of 1% of the transaction size to each filled order by default.

As shown below, after applying 1% commission to the strategy’s orders on the same dataset, the strategy report shows a significantly reduced net profit, as well as increased volatility in the strategy’s cumulative returns and an elevated maximum drawdown. These results highlight the impact that commission can have on a strategy’s simulated performance:
