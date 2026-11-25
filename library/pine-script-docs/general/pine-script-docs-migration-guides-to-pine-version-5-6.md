---
title: "To Pine Script® version 5: Invalid argument ‘when’ in ‘strategy.close’ call"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-5
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use To Pine Script® version 5: Invalid argument ‘when’ in ‘strategy.close’ call."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-5-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-5-7.md
---

# To Pine Script® version 5

> Source: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-5 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use To Pine Script® version 5: Invalid argument ‘when’ in ‘strategy.close’ call.

## Invalid argument ‘when’ in ‘strategy.close’ call

This is caused by a confusion between [strategy.entry()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy%7Bdot%7Dentry) and [strategy.close()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy%7Bdot%7Dclose).

The second parameter of [strategy.close()](https://www.tradingview.com/pine-script-reference/v5/#fun_strategy%7Bdot%7Dclose) is when, which expects a “bool” argument. In v4, it was allowed to use strategy.long an argument because it was a “bool”. With v5, however, named built-in constants must be used as arguments, so strategy.long is no longer allowed as an argument to the when parameter.

The strategy.close("Short", strategy.long) call in this code is equivalent to strategy.close("Short"), which is what must be used in v5:

```
// Will cause an error during conversion
if (longCondition)
    strategy.close("Short", strategy.long)
    strategy.entry("Long", strategy.long)

// Will work in v5:
if (longCondition)
    strategy.close("Short")
    strategy.entry("Long", strategy.long)
```

See the [Some function parameters now require built-in arguments](by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-5.md) section of this guide for more information.

## Cannot call ‘input.int’ with argument ‘minval’=‘%value%‘. An argument of ‘literal float’ type was used but a ‘const int’ is expected

In v4, it was possible to pass a “float” argument to minval when an “int” value was being input. This is no longer possible in v5; “int” values are required for “int” inputs:

```
// Works in v4, will break on conversion because minval is a 'float' value
int_input = input(1, "Integer", input.integer, minval = 1.0)

// Works in v5
int_input = input.int(1, "Integer", minval = 1)
```

See the User Manual’s page on [Inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md), and the [Some function parameters now require built-in arguments](by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-5.md) section of this guide for more information.

## Removed functions and variables

| v4 | v5 |
| input.bool input | Replaced by input.bool() |
| input.color input | Replaced by input.color() |
| input.float input | Replaced by input.float() |
| input.integer input | Replaced by input.int() |
| input.resolution input | Replaced by input.timeframe() |
| input.session input | Replaced by input.session() |
| input.source input | Replaced by input.source() |
| input.string input | Replaced by input.string() |
| input.symbol input | Replaced by input.symbol() |
| input.time input | Replaced by input.time() |
| iff() | Use the ?: operator instead |
| offset() | Use the [] operator instead |
