---
title: "pine-script-docs errors--CE10117: Replacing unrolled statements with loops (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/CE10117
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use pine-script-docs errors--CE10117: Replacing unrolled statements with loops (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117-13.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117-15.md
---

# pine-script-docs errors--CE10117

> Source: https://www.tradingview.com/pine-script-docs/errors/CE10117 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--CE10117: Replacing unrolled statements with loops (cont. 1).

## Replacing unrolled statements with loops (cont. 1)

```
//@version=6
indicator("Replacing unrolled code with loops demo")

//@variable The number of past `close` values, over the latest 50 bars, that are greater than the current `close` value.
int higherCloses = 0

// Add 1 to the `higherCloses` value for each past `close` value that is greater than the current value.
// All of these statements add separate tokens to the translated code.
higherCloses += close[1]  > close ? 1 : 0
higherCloses += close[2]  > close ? 1 : 0
higherCloses += close[3]  > close ? 1 : 0
higherCloses += close[4]  > close ? 1 : 0
higherCloses += close[5]  > close ? 1 : 0
higherCloses += close[6]  > close ? 1 : 0
higherCloses += close[7]  > close ? 1 : 0
higherCloses += close[8]  > close ? 1 : 0
higherCloses += close[9]  > close ? 1 : 0
higherCloses += close[10] > close ? 1 : 0
higherCloses += close[21] > close ? 1 : 0
higherCloses += close[22] > close ? 1 : 0
higherCloses += close[23] > close ? 1 : 0
higherCloses += close[24] > close ? 1 : 0
higherCloses += close[25] > close ? 1 : 0
higherCloses += close[26] > close ? 1 : 0
higherCloses += close[27] > close ? 1 : 0
higherCloses += close[28] > close ? 1 : 0
higherCloses += close[29] > close ? 1 : 0
higherCloses += close[30] > close ? 1 : 0
higherCloses += close[31] > close ? 1 : 0
higherCloses += close[32] > close ? 1 : 0
higherCloses += close[33] > close ? 1 : 0
higherCloses += close[34] > close ? 1 : 0
higherCloses += close[35] > close ? 1 : 0
higherCloses += close[36] > close ? 1 : 0
higherCloses += close[37] > close ? 1 : 0
higherCloses += close[38] > close ? 1 : 0
higherCloses += close[39] > close ? 1 : 0
higherCloses += close[40] > close ? 1 : 0
higherCloses += close[41] > close ? 1 : 0
higherCloses += close[42] > close ? 1 : 0
higherCloses += close[43] > close ? 1 : 0
higherCloses += close[44] > close ? 1 : 0
higherCloses += close[45] > close ? 1 : 0
higherCloses += close[46] > close ? 1 : 0
higherCloses += close[47] > close ? 1 : 0
higherCloses += close[48] > close ? 1 : 0
higherCloses += close[49] > close ? 1 : 0
higherCloses += close[50] > close ? 1 : 0

plot(higherCloses)
```

## Replacing unrolled statements with loops (cont. 2)

We can reduce our script’s token count by replacing all the repetitive statements with a single loop that executes the required logic iteratively. The script version below uses a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop that increments its counter variable (i) from 1 to 50. The single statement in the loop’s local block increments the higherCloses value on each iteration where the value of close[i] is greater than the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) value on the current bar. This version of the script achieves the same result as the previous version, but its compiled size is significantly smaller:

```
//@version=6
indicator("Replacing unrolled code with loops demo")

//@variable The number of past `close` values, over the latest 50 bars, that are greater than the current `close` value.
int higherCloses = 0

// Add 1 to the `higherCloses` value for each past `close` value that is greater than the current value.
// This loop consumes fewer tokens than an equivalent set of unrolled statements, and it is easier to maintain.
for i = 1 to 50
    higherCloses += close[i] > close ? 1 : 0

plot(higherCloses)
```

Note

If a set of unrolled statements depend on past values of variables or expressions defined within a local block or a function call scope, keeping them out of a loop is typically necessary for correct results. For example, a statement containing a call to the [ta.rsi()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.rsi) function causes compiler warning [CW10003](by-subject/pine-script-docs/general/pine-script-docs-errors-cw10003.md) when used inside a loop, because the function call references past values from its scope internally.
