---
title: "Strategies: How do I place a trailing stop loss?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: How do I place a trailing stop loss?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-13.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-15.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/faq/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: How do I place a trailing stop loss?.

## How do I place a trailing stop loss?

A trailing stop loss limits a trader’s losses while allowing a position to remain open as long as the price moves favorably.

Strategies can create trailing stops either by using the built-in functionality of the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) function or by creating custom trailing stop-loss logic.

Trailing stops set in the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) use live price updates in realtime but [assumed price movements](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) for historical bars. These assumptions can cause [repainting](by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting.md). This type of trailing stop is therefore potentially more responsive but less accurate.

Custom trailing stop values are typically updated at the close of each bar, and so do not capture realtime intrabar price movements with the same responsiveness. This delay helps to avoid repainting strategy results.

#### Using built-in trailing stop functionality

To set a trailing stop in the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) function, specify both when the trail should activate and how far behind price it should trail.

Activation level

When price crosses this level, the trailing stop activates. The activation level can be set as a number of ticks past the entry price via the trail_points parameter, or as a price value via the trail_price parameter.

Trail offset

After it activates, the stop loss trails behind the bar’s [high](https://www.tradingview.com/pine-script-reference/v6/#var_high) or [low](https://www.tradingview.com/pine-script-reference/v6/#var_low) price by this distance, defined in ticks using the trail_offset parameter.

## How do I place a trailing stop loss? (cont. 1)

In the following long-only example script, the [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) function uses the trail_points and trail_offset parameters to set a trailing stop. The stop-loss trails the [high](https://www.tradingview.com/pine-script-reference/v6/#var_high), minus the offset points, after it activates. The script creates and plots a separate trailingStop variable to visualize the trailing stop price that the function calculates internally, although this is not necessary for the trailing stop to function. We also set a separate stop-loss order to close trades that go too low before they trigger the trailing stop.
