---
title: "To Pine Script® version 5: Removed an ​rsi()​ overload"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-5
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use To Pine Script® version 5: Removed an ​rsi()​ overload."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-5-3.md
---

# To Pine Script® version 5

> Source: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-5 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use To Pine Script® version 5: Removed an ​rsi()​ overload.

## Removed an ​rsi()​ overload

In v4, the [rsi()](https://www.tradingview.com/pine-script-reference/v4/#fun_rsi) function had two different overloads:
- rsi(series float, simple int) for the normal RSI calculation, and
- rsi(series float, series float) for an overload used in the MFI indicator, which did a calculation equivalent to 100.0 - (100.0 / (1.0 + arg1 / arg2)).

This caused a single built-in function to behave in two very different ways, and it was difficult to distinguish which one applied because it depended on the type of the second argument. As a result, a number of indicators misused the function and were displaying incorrect results. To avoid this, the second overload was removed in v5.

The [ta.rsi()](https://www.tradingview.com/pine-script-reference/v5/#fun_ta%7Bdot%7Drsi) function in v5 only accepts a “simple int” argument for its length parameter. If your v4 code used the now deprecated overload of the function with a float second argument, you can replace the whole rsi() call with the following formula, which is equivalent:

```
100.0 - (100.0 / (1.0 + arg1 / arg2))
```

## Removed an ​rsi()​ overload (cont. 1)

Note that when your v4 code used a “series int” value as the second argument to [rsi()](https://www.tradingview.com/pine-script-reference/v4/#fun_rsi), it was automatically cast to “series float” and the second overload of the function was used. While this was syntactically correct, it most probably did not yield the result you expected. In v5, [ta.rsi()](https://www.tradingview.com/pine-script-reference/v5/#fun_ta%7Bdot%7Drsi) requires a “simple int” for the argument to length, which precludes dynamic (or “series”) lengths. The reason for this is that RSI calculations use the [ta.rma()](https://www.tradingview.com/pine-script-reference/v5/#fun_ta%7Bdot%7Drma) moving average, which is similar to [ta.ema()](https://www.tradingview.com/pine-script-reference/v5/#fun_ta%7Bdot%7Dema) in that it relies on a length-dependent recursive process using the values of previous bars. This makes it impossible to achieve correct results with a “series” length that could vary bar to bar.

If your v4 code used a length that was “const int”, “input int” or “simple int”, no changes are required.

## Reserved keywords

A number of words are reserved and cannot be used for variable or function names. They are: catch, class, do, ellipse, in, is, polygon, range, return, struct, text, throw, try. If your v4 indicator uses any of these, rename your variable or function for the script to work in v5.
