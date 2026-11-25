---
title: "Release notes: July 2026 (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: July 2026 (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-7.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: July 2026 (cont. 2).

## July 2026 (cont. 2)

- The former “Verify price for limit orders” input in the “Properties” tab has been replaced by a “Limit order execution” dropdown input, with a fixed set of options for defining assumptions about [unfilled limit orders](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md). Programmers can still specify an alternative default assumption by including a backtest_fill_limits_assumption argument in the declaration statement.
- The checkbox for filling orders immediately after creating them on a bar’s closing tick has been replaced by an “Order execution delay” input. The default state of the input is still defined by the declaration statement’s process_orders_on_close parameter.
- The “Margin for long positions” and “Margin for short positions” inputs in the “Properties” tab have been replaced by “Long leverage” and “Short leverage” inputs, allowing users to define a specific level of leverage for the strategy rather than calculating margin percentages. However, for backward compatibility, the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) function still includes margin_long and margin_short parameters, which define the strategy’s default margin percentages directly. The strategy converts the arguments to leverage quantities and displays the converted values in these new inputs. See the [Margin and leverage](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) section of the [Strategies](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) page for more information.

Refer to the [Strategies](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) page to learn more about the current features of strategy scripts and the updated user interface.

#### Automatic parentheses

## July 2026 (cont. 3)

We’ve improved [line wrapping](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md) functionality in the Pine Editor. When a programmer presses the Enter key to break part of a single-line expression and wrap it across lines, the editor now automatically encloses the expression in a pair of parentheses. This improvement reduces the need to insert indentation or parentheses manually when wrapping a single-line expression after writing it. For example:

```
//@version=6
indicator("Auto parentheses demo")

// Press `Enter` to break any part of the expression following the `=` operator.
// The Pine Editor automatically encloses the entire expression in a pair of parentheses.
// Programmers no longer need to add indentation or parentheses manually for the code to compile.
float someValue = time > chart.left_visible_bar_time and last_bar_time <= chart.right_visible_bar_time ? close > open ? high : low : na

plot(someValue)
```
