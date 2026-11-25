---
title: "Strategies: Individual trade information (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: Individual trade information (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-66.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-68.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: Individual trade information (cont. 4).

## Individual trade information (cont. 4)

The strategy places a new entry order when the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) crosses above the median value without reaching the highest value, but only if the number of open trades is less than five. It exits each position using [stop-loss](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) orders from [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) or a [market order](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) from [strategy.close_all()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close_all). Each successive entry order’s ID depends on the number of open trades. The first entry ID in each position is "Buy0", and the last possible entry ID is "Buy4".

The script calls strategy.closedtrades.*() functions within a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop to access closed trade entry IDs, profits, entry bar indices, and exit bar indices. It uses this information to calculate the total number of closed trades with the specified entry ID, the number of winning trades, the average number of bars per trade, and the total profit from all the trades. The script then organizes this information in a [formatted string](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) and displays the result using a single-cell [table](https://www.tradingview.com/pine-script-reference/v6/#type_table):
