---
title: "To Pine Script® version 6: Explicit “bool” casting"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use To Pine Script® version 6: Explicit “bool” casting."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6-5.md
---

# To Pine Script® version 6

> Source: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use To Pine Script® version 6: Explicit “bool” casting.

## Explicit “bool” casting

In Pine v6, “int” and “float” values are no longer implicitly cast to “bool”.

In Pine v5, values of “int” and “float” types can be implicitly cast to “bool” when an expression or function requires a boolean value. In such cases, na, 0, or 0.0 are considered false, and any other value is considered true.

For example, take a look at this conditional expression:

```
color expr = bar_index ? color.green : color.red
```

It assigns color.red to expr on the first bar of the chart, because that bar has a bar_index of 0, and then assigns color.green on every following bar, because any nonzero value is true. The ternary operator [?:](https://www.tradingview.com/pine-script-reference/v6/#op_?:) expects a “bool” expression for its condition, but in v5 it can also accept a numeric value as its conditional expression, which it automatically converts (implicitly casts) to a “bool”.

In v6, scripts must explicitly cast a numeric value to “bool” to use it where a “bool” type is required.

Fix: Wrap the numeric value with the [bool()](https://www.tradingview.com/pine-script-reference/v6/#fun_bool) function to cast it explicitly.

```
color expr = bool(bar_index) ? color.green : color.red
```

## Boolean values cannot be ​na​

In v6, “bool” values can no longer be na. Consequently, the [na()](https://www.tradingview.com/pine-script-reference/v6/#fun_na), [nz()](https://www.tradingview.com/pine-script-reference/v6/#fun_nz), and [fixnan()](https://www.tradingview.com/pine-script-reference/v6/#fun_fixnan) functions no longer accept “bool” types.

In v5, “[bool](https://www.tradingview.com/pine-script-reference/v6/#type_bool)” variables have three possible values: they can be true, false, or na. The boolean na value behaves differently from both  true and false:
-

When implicitly cast to “bool”, na is evaluated as false.
-

The boolean na value is not considered equal to false when compared using the == operator.
-

When the boolean na value is passed to the [na()](https://www.tradingview.com/pine-script-reference/v6/#fun_na) function, it returns true, whereas na(true) and na(false) both return false.

To manage the boolean na value, the [na()](https://www.tradingview.com/pine-script-reference/v6/#fun_na), [nz()](https://www.tradingview.com/pine-script-reference/v6/#fun_nz), and [fixnan()](https://www.tradingview.com/pine-script-reference/v6/#fun_fixnan) functions in v5 have overloads that accept “bool” type arguments. This third boolean state leads to occasional confusion in v5 scripts.

In v6, this is no longer the case: a “bool” must be either true or false, with no third state. This means that in v6 scripts:
-

A variable declared as “bool” can no longer be assigned na as its default value.
-

In conditional expressions like [if](https://www.tradingview.com/pine-script-reference/v5/#kw_if) and [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch), if the return type of the expression is “bool”, any unspecified condition returns false instead of na.
-
