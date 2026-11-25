---
title: "To Pine Script® version 5: Removed ​iff()​ and ​offset()​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-5
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use To Pine Script® version 5: Removed ​iff()​ and ​offset()​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-5-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-5-4.md
---

# To Pine Script® version 5

> Source: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-5 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use To Pine Script® version 5: Removed ​iff()​ and ​offset()​.

## Removed ​iff()​ and ​offset()​

The [iff()](https://www.tradingview.com/pine-script-reference/v4/#fun_iff) and [offset()](https://www.tradingview.com/pine-script-reference/v4/#fun_offset) functions have been removed. Code using the [iff()](https://www.tradingview.com/pine-script-reference/v4/#fun_iff) function can be rewritten using the ternary operator:

```
// iff(<condition>, <return_when_true>, <return_when_false>)
// Valid in v4, not valid in v5
barColorIff = iff(close >= open, color.green, color.red)
// <condition> ? <return_when_true> : <return_when_false>
// Valid in v4 and v5
barColorTernary = close >= open ? color.green : color.red
```

Note that the ternary operator is evaluated “lazily”; only the required value is calculated (depending on the condition’s evaluation to true or false). This is different from [iff()](https://www.tradingview.com/pine-script-reference/v4/#fun_iff), which always evaluated both values but returned only the relevant one.

Some functions require evaluation on every bar to correctly calculate, so you will need to make special provisions for these by pre-evaluating them before the ternary:

```
// `iff()` in v4: `highest()` and `lowest()` are calculated on every bar
v1 = iff(close > open, highest(10), lowest(10))
plot(v1)
// In v5: forced evaluation on every bar prior to the ternary statement.
h1 = ta.highest(10)
l1 = ta.lowest(10)
v1 = close > open ? h1 : l1
plot(v1)
```

The [offset()](https://www.tradingview.com/pine-script-reference/v4/#fun_offset) function was deprecated because the more readable [ [] ](https://www.tradingview.com/pine-script-reference/v5/#op_%5B%5D) operator is equivalent:

```
// Valid in v4. Not valid in v5.
prevClosev4 = offset(close, 1)
// Valid in v4 and v5.
prevClosev5 = close[1]
```

## Split of ​input()​ into several functions

The v4 [input()](https://www.tradingview.com/pine-script-reference/v4/#fun_input) function was becoming crowded with a plethora of overloads and parameters. We split its functionality into different functions to clear that space and provide a more robust structure to accommodate the additions planned for inputs. Each new function uses the name of the input.* type of the v4 input() call it replaces. E.g., there is now a specialized [input.float()](https://www.tradingview.com/pine-script-reference/v5/#fun_input%7Bdot%7Dfloat) function replacing the v4 input(1.0, type = input.float) call. Note that you can still use input(1.0) in v5, but because only [input.float()](https://www.tradingview.com/pine-script-reference/v5/#fun_input%7Bdot%7Dfloat) allows for parameters such as minval, maxval, etc., it is more powerful. Also note that [input.int()](https://www.tradingview.com/pine-script-reference/v5/#fun_input%7Bdot%7Dint) is the only specialized input function that does not use its equivalent v4 input.integer name. The input.* constants have been removed because they were used as arguments for the type parameter, which was deprecated.

To convert, for example, a v4 script using an input of type input.symbol, the [input.symbol()](https://www.tradingview.com/pine-script-reference/v5/#fun_input%7Bdot%7Dsymbol) function must be used in v5:

```
// Valid in v4. Not valid in v5.
aaplTicker = input("AAPL", type = input.symbol)
// Valid in v5
aaplTicker = input.symbol("AAPL")
```

The [input()](https://www.tradingview.com/pine-script-reference/v5/#fun_input) function persists in v5, but in a simpler form, with less parameters. It has the advantage of automatically detecting input types “bool/color/int/float/string/source” from the argument used for defval:

```
// Valid in v4 and v5.
// While "AAPL" is a valid symbol, it is only a string here because `input.symbol()` is not used.
tickerString = input("AAPL", title = "Ticker string")
```
