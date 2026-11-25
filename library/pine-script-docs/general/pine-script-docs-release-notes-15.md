---
title: "Release notes: March 2025"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: March 2025."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-14.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-16.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: March 2025.

## March 2025

We’ve added a setter function for boxes: [box.set_xloc()](https://www.tradingview.com/pine-script-reference/v6/#fun_box.set_xloc). It is similar to the *.set_xloc() functions for lines and labels. The function sets the left and right coordinates of the box borders, and defines whether their values represent bar indices or UNIX timestamps.

#### For loop updates

The [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop structure has updated boundary-checking behavior. Previously, any [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) statement established the loop counter’s end boundary (to_num) before starting the first iteration, and the final possible counter value could not change during the loop’s execution. Changing the result of an expression used as a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop’s to_num argument inside the local scope did not affect the loop’s iteration range.

Now, a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop evaluates the to_num boundary dynamically, before every iteration. With this update, the loop statement can modify its stopping condition after any change to the to_num argument’s result across iterations.

To learn more about this new behavior, refer to the [for loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) section of the [Loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) page and the [Dynamic for loop boundaries](by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6.md) section of the [v6 migration guide](by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6.md).

## February 2025

We’ve removed the scope count limit. Previously, any script’s total number of scopes, including the global scope and all local scopes from [user-defined functions](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) and [methods](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md), [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md), [conditional structures](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md), [user-defined types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), and [enums](by-subject/pine-script-docs/general/pine-script-docs-language-enums.md), was limited to 550. Now, scripts can contain an indefinite number of local scopes from these structures.

We’ve introduced two new built-in variables, bid and ask, providing access to real-time market prices:
- [bid](https://www.tradingview.com/pine-script-reference/v6/#var_bid) - represents the highest price an active buyer is willing to pay for the instrument at its current value.
- [ask](https://www.tradingview.com/pine-script-reference/v6/#var_ask) - represents the lowest price an active seller will accept for the instrument at its current value.

These variables are only available on the "1T" timeframe. On other timeframes, their values are na.

## December 2024

The [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) function has updated calculation behaviors. Previously, calls to this command with arguments for the absolute and relative parameters defining a price level for the same exit order always prioritized the absolute parameter and ignored the relative one. For example, a call with specified limit and profit values always ignored the profit value. Now, the command evaluates both related parameters and uses the level that the market price is expected to activate first. See [this section](by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6.md) of the [v6 migration guide](by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6.md) for more information.

## November 2024

#### Introducing Pine Script v6

Pine Script has graduated to v6! Starting today, future Pine updates will apply exclusively to this version. Therefore, we recommend converting existing v5 scripts to access new features as we roll them out. See our [migration guide](by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6.md) to understand the changes to existing Pine behaviors and learn how to convert scripts to v6.
