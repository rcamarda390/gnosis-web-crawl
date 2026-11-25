---
title: "Loops: ​for​ loops (cont. 9)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/loops
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Loops: ​for​ loops (cont. 9)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-11.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-13.md
---

# Loops

> Source: https://www.tradingview.com/pine-script-docs/language/loops · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Loops: ​for​ loops (cont. 9).

## ​for​ loops (cont. 9)

It’s important to note that a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop’s header dynamically evaluates the to_num value at the start of every iteration. If the to_num argument is a variable and the script changes its value during an iteration, the loop uses the new value to update its stopping condition. Likewise, the stopping condition can change across iterations when the to_num argument is an expression or function call that depends on data modified in the loop’s scope, such as a call to [array.size()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.size) on a locally resized [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) or [str.length()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.length) on an adjusted string. Therefore, scripts can use [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loops to perform iterative tasks where the exact number of required iterations is not predictable in advance, similar to [while](https://www.tradingview.com/pine-script-reference/v6/#kw_while) loops.

## ​for​ loops (cont. 10)

For example, the following script uses a dynamic [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop to determine the historical offset of the most recent bar whose [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) differs from the current bar’s [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) by at least one standard deviation. The script declares a barOffset variable with an initial value of zero and uses that variable to define the loop counter’s to_num boundary. Within the loop’s scope, the script increments the barOffset by one if the referenced bar’s close is not far enough from the current bar’s value. Each time the barOffset value increases, the loop increases its final counter value, allowing an extra iteration. The script plots the barOffset and the corresponding bar’s [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) for visual reference:

## ​for​ loops (cont. 11)

```
//@version=6
indicator("`for` loop with dynamic `to_num` demo")

//@variable The length of the standard deviation.
int lengthInput = input.int(20, "Length", 1, 4999)

//@variable The standard deviation of `close` prices over `lengthInput` bars.
float stdev = ta.stdev(close, lengthInput)

//@variable The minimum bars back where the past bar's `close` differs from the current `close` by at least `stdev`.
//          Used as the weight value in the weighted average.
int barOffset = 0

// Define a `for` loop that iterates from 0 to `barsBack`.
for i = 0 to barOffset
    // Add 1 for each bar where the distance from that bar's `close` to the current bar's `close` is less than `stdev`.
    // Each time `barsBack` increases, it changes the loop's `to_num` boundary, allowing another iteration.
    barOffset += math.abs(close - close[i]) < stdev ? 1 : 0

//@variable A gradient color for the `barOffset` plot.
color offsetColor = color.from_gradient(barOffset, 0, lengthInput, color.blue, color.orange)

// Plot the `barOffset` in a separate pane.
plot(barOffset, "Bar offset", offsetColor, 1, plot.style_columns)
// Plot the historical `close` price from `barOffset` bars back in the main chart pane.
plot(close[barOffset], "Historical bar's price", color.blue, 3, force_overlay = true)
```

Note that:
- Changing the to_num value on an iteration does not affect the established direction in which the loop adjusts its counter variable. For instance, if the loop in this example changed barOffset to -1 on any iteration, it would stop immediately after that iteration ends without reducing the i value.
- The script uses force_overlay = true in the second [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) call to display the historical closing price on the main chart pane.
