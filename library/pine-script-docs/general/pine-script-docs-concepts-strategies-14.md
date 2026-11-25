---
title: "Strategies: Stop and stop-limit orders"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: Stop and stop-limit orders."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-13.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-15.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: Stop and stop-limit orders.

## Stop and stop-limit orders

A stop order is an instruction to activate a new [market](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) or [limit](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) order when the market price reaches a specific price or a worse value (higher than specified for long orders and lower than specified for short orders). To simulate a stop order, pass a price value to the stop parameter of an applicable [order placement command](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md).

If a strategy generates a stop order at a better value than the current market price, it activates the subsequent order without waiting for the market price to reach that value.

The following example script calls the [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) with a stop argument to place a stop order 800 ticks above the current [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) value while executing on the bar that is 100 bars before the last bar. It also draws a [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) to indicate the bar on which it created the order, and it draws a horizontal [line](https://www.tradingview.com/pine-script-reference/v6/#type_line) at the stop price.

The following example calls [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) to place a stop order 800 ticks above the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) 100 bars before the last historical chart bar. It also draws a [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) on the bar where it creates the order and a [line](https://www.tradingview.com/pine-script-reference/v6/#type_line) to display the stop price. As we see in the chart below, the strategy enters a long position immediately after the price crosses the stop level:

## Stop and stop-limit orders (cont. 1)

```
//@version=6
strategy("Stop order demo", overlay = true)

//@function Draws a line and a label with specified text at a given price level.
debugLabel(float price, string txt) =>
    label.new(
         bar_index, high, text = txt, color = color.teal, textcolor = color.white,
         style = label.style_label_lower_right, size = size.large
     )
    line.new(bar_index, high, bar_index, price, style = line.style_dotted, color = color.teal)
    line.new(
         bar_index, price, bar_index + 1, price, color = color.teal, extend = extend.right,
         style = line.style_dashed
     )

// Place a long stop order and draw a label and line 100 bars before the last bar.
if last_bar_index - bar_index == 100
    float stopPrice = close + syminfo.mintick * 800
    debugLabel(stopPrice, "Long Stop order created")
    strategy.entry("Long", strategy.long, stop = stopPrice)
```

Note that:
- A basic stop order is essentially the opposite of a limit order in terms of its execution based on the market price. If we use a limit order instead of a stop order in this scenario, the order executes immediately on the next bar. See the [Limit orders](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) section above for an example.

If a [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) or [strategy.order()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.order) call includes a stop and limit argument, it creates a stop-limit order. Unlike a basic stop order, which triggers a market order when the current price is at the stop level or a worse value, a stop-limit order creates a subsequent limit order to fill at the specified limit price.
