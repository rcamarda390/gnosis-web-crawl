---
title: "User-defined functions: Qualifier keywords (cont. 6)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/user-defined-functions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use User-defined functions: Qualifier keywords (cont. 6)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-11.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-13.md
---

# User-defined functions

> Source: https://www.tradingview.com/pine-script-docs/language/user-defined-functions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use User-defined functions: Qualifier keywords (cont. 6).

## Qualifier keywords (cont. 6)

```
//@version=6
indicator("Inconsistent behavior demo", overlay = true, behind_chart = false)

//@function Calculates a moving average of a `source` series over `length` bars.
//          The selected average calculation depends on the `avgType` value.
calcAvg(float source, int length, string avgType) =>
    switch avgType
        "ema" => ta.ema(source, length)
        "sma" => ta.sma(source, length)
        "wma" => ta.wma(source, length)
        "hma" => ta.hma(source, length)

//@variable The 10-bar EMA of *consecutive* `close` values.
float avg1 = calcAvg(close, 10, "ema")
//@variable The EMA of `close` values from *even* bar indices, or the SMA of values from *odd* bar indices.
//          Either average uses only the values from *every other bar* in its calculation, **not** consecutive bars.
float avg2 = calcAvg(close, 10, bar_index % 2 == 0 ? "ema" : "sma")

// Plot `avg1` and `avg2` for comparison.
plot(avg1, "Consistent EMA", color.blue, 4)
plot(avg2, "Inconsistent EMA/SMA", color.purple, 3)
```

To ensure that any calcAvg() call calculates consistent averages without modifying the function’s logic, we can prevent it from using dynamic avgType arguments by prefixing the parameter declaration with the [simple](https://www.tradingview.com/pine-script-reference/v6/#type_simple) keyword. With this change, the compiler does not raise a warning about the function – as long as the script evaluates calls to the function on every bar – because any calcAvg() call must always use the same ta.*() function. Now, if the script attempts to pass a “series string” value to avgType, a compilation error occurs:

## Qualifier keywords (cont. 7)

```
//@version=6
indicator("Promoting consistency with qualifier keywords demo", overlay = true, behind_chart = false)

//@function Calculates a moving average of a `source` series over `length` bars.
//          The selected average calculation depends on the `avgType` value.
//          The average type *cannot change* across bars.
calcAvg(float source, int length, simple string avgType) =>
    switch avgType
        "ema" => ta.ema(source, length)
        "sma" => ta.sma(source, length)
        "wma" => ta.wma(source, length)
        "hma" => ta.hma(source, length)

// This `calcAvg()` call works successfully, because the `avgType` argument is a "const string" value.
float avg1 = calcAvg(close, 10, "ema")
// This `calcAvg()` call now causes an error, because a dynamic `avgType` argument is *not allowed*.
float avg2 = calcAvg(close, 10, bar_index % 2 == 0 ? "ema" : "sma")

// Plot `avg1` and `avg2` for comparison.
plot(avg1, "Consistent EMA", color.blue, 4)
plot(avg2, "Inconsistent EMA/SMA", color.purple, 3)
```
