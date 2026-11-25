---
title: "Strategies: ​strategy.exit()​ (cont. 18)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: ​strategy.exit()​ (cont. 18)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-29.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-31.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: ​strategy.exit()​ (cont. 18).

## ​strategy.exit()​ (cont. 18)

Note that:
- We included pyramiding = 100 in the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement, allowing the position to include up to 100 open trades from [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) orders.
- The script uses [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) and a [bgcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_bgcolor) call to signify when order placement starts and stops and when the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) call occurs.
- The script draws a [line](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) and a label at the lowest entry price to show the value the market price must reach to close the entire position.

We can observe the unique exit behavior of the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) command in this example by comparing the code itself with the script’s visuals. The script calls the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) command one time, only on the bar with the blue label. However, that single call places exit orders for every entry that occurs before or on that bar, then continues placing exit orders for each new entry after that bar. This behavior occurs because the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) function cannot determine when to stop placing orders if it does not link to entries with a specific ID. In this case, the command only ceases to create new exit orders only after the position fully closes.

## ​strategy.exit()​ (cont. 19)

The above script exhibits different behaviors if we include a from_entry argument in the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) call. If a call to this command specifies a from_entry ID, the exit orders apply to entries that the strategy created before or on the bar of the call using that ID. The command does not place exit orders for subsequent entries created after the bar in that case, even if those entries have the same ID.

In the script version below, we added from_entry = "Entry" to our script’s [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) call to specify that it produces exit orders only for entries that have the “Entry” ID. Only 17 exits occur across the same range this time, each corresponding to an entry order created before or on the bar with the blue label. The call does not generate new orders for any trade that the strategy opens after that bar, regardless of their entry ID:
