---
title: "pine-script-docs errors--CE10117: Encapsulating code in functions (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/CE10117
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use pine-script-docs errors--CE10117: Encapsulating code in functions (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117-15.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117-17.md
---

# pine-script-docs errors--CE10117

> Source: https://www.tradingview.com/pine-script-docs/errors/CE10117 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--CE10117: Encapsulating code in functions (cont. 2).

## Encapsulating code in functions (cont. 2)

```
//@version=6
indicator("Encapsulating code in functions demo")

//@variable The average Efficiency Ratio measured across multiple periods that are powers of 2.
float avgEfficiency = 0.0

// Calculate each period's value as the ratio of absolute change to the total bar-by-bar change over the period,
// and add it to the total. Each repetitive expression here contributes to the script's compiled size.
avgEfficiency += math.abs(ta.change(close, 8)) / math.sum(math.abs(close - close[1]), 8)
avgEfficiency += math.abs(ta.change(close, 16)) / math.sum(math.abs(close - close[1]), 16)
avgEfficiency += math.abs(ta.change(close, 32)) / math.sum(math.abs(close - close[1]), 32)
avgEfficiency += math.abs(ta.change(close, 64)) / math.sum(math.abs(close - close[1]), 64)
avgEfficiency += math.abs(ta.change(close, 128)) / math.sum(math.abs(close - close[1]), 128)
avgEfficiency += math.abs(ta.change(close, 256)) / math.sum(math.abs(close - close[1]), 256)
avgEfficiency += math.abs(ta.change(close, 512)) / math.sum(math.abs(close - close[1]), 512)
avgEfficiency += math.abs(ta.change(close, 1024)) / math.sum(math.abs(close - close[1]), 1024)
avgEfficiency += math.abs(ta.change(close, 2048)) / math.sum(math.abs(close - close[1]), 2048)

// Divide the result by 9 to calculate the average.
avgEfficiency /= 9

plot(avgEfficiency, "Average ER")
```

## Encapsulating code in functions (cont. 3)

We can reduce our script’s size by encapsulating the structure of the repetitive expressions within a user-defined function, then replacing each expression with a concise function call. The script version below defines a calcER() function, which calculates the Efficiency Ratio of [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) values over a specified length. It then uses a call to this function instead of the repeated expressions in each addition assignment operation. Each calcER() call is not inlined; the compiler adds tokens only for the function’s reference and its single argument. Therefore, in addition to being visibly more compact, this version has a smaller compiled size:

```
//@version=6
indicator("Encapsulating code in functions demo")

//@function Calculates the Kaufman's Efficiency Ratio for `close` values over a specified length.
//          The compiler does not inline this function's body into each function call. The calculations in the
//          function's body are defined only once in the compiled code.
calcER(int length) =>
    math.abs(ta.change(close, length)) / math.sum(math.abs(close - close[1]), length)

//@variable The average Efficiency Ratio measured across multiple periods that are powers of 2.
float avgEfficiency = 0.0

// Calculate each period's value as the ratio of absolute change to the total bar-by-bar change over the period,
// and add it to the total.
// The concise `calcER()` calls below add tokens only for the function's reference and each "int" argument.
// Therefore, each repetitive statement here has a lower impact on the compiled size.
avgEfficiency += calcER(8)
avgEfficiency += calcER(16)
avgEfficiency += calcER(32)
avgEfficiency += calcER(64)
avgEfficiency += calcER(128)
avgEfficiency += calcER(256)
avgEfficiency += calcER(512)
avgEfficiency += calcER(1024)
avgEfficiency += calcER(2048)

// Divide the result by 9 to calculate the average.
avgEfficiency /= 9

plot(avgEfficiency, "Average ER")
```
