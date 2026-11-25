---
title: "Loops: ​for​ loops (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/loops
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Loops: ​for​ loops (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-8.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-10.md
---

# Loops

> Source: https://www.tradingview.com/pine-script-docs/language/loops · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Loops: ​for​ loops (cont. 2).

## ​for​ loops (cont. 2)

The direction in which a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop adjusts its counter depends on the initial from_num and to_num values in the loop’s header, and the direction does not change across iterations. The loop counts upward after each iteration when the to_num value is above the from_num value, as shown in the previous example. If the to_num value is below the from_num value, the loop counts downward instead.

The script below calculates and plots the [volume-weighted moving average (VWMA)](https://www.tradingview.com/support/solutions/43000592293-volume-weighted-moving-average-vwma/) of [open](https://www.tradingview.com/pine-script-reference/v6/#var_open) prices across a specified number of bars. Then, it uses a downward-counting [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop to compare the last historical bar’s value to the values from previous bars, starting with the oldest bar in the specified lookback window. On each loop iteration, the script retrieves a previous bar’s vwmaOpen value, calculates the difference from the current bar’s value, and displays the result in a [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) at the past bar’s opening price:

## ​for​ loops (cont. 3)

```
//@version=6
indicator("`for` loop demo", "VWMA differences", true, max_labels_count = 500)

//@variable Display color for indicator visuals.
const color DISPLAY_COLOR = color.rgb(17, 127, 218)

//@variable The number of bars in the `vwmaOpen` calculation.
int maLengthInput = input.int(20, "VWMA length", 1)
//@variable The number of past bars to look back through and compare to the current bar.
int lookbackInput = input.int(15, "Lookback length", 1, 500)

//@variable The volume-weighted moving average of `open` values over `maLengthInput` bars.
float vwmaOpen = ta.vwma(open, maLengthInput)

if barstate.islastconfirmedhistory
    // Define a `for` loop that counts *downward* from `i == lookbackInput` to `i == 1`.
    for i = lookbackInput to 1
        //@variable The difference between the `vwmaOpen` from `i` bars ago and the current `vwmaOpen`.
        float vwmaDifference = vwmaOpen[i] - vwmaOpen
        //@variable A "string" representation of `vwmaDifference`, rounded to two fractional digits.
        string displayText = (vwmaDifference > 0 ? "+" : "") + str.tostring(vwmaDifference, "0.00")
        // Draw a label showing the `displayText` at the `open` of the bar from `i` bars back.
        label.new(
             bar_index - i, open[i], displayText, textcolor = color.white, color = DISPLAY_COLOR,
             style = label.style_label_lower_right, size = size.normal
         )

// Plot the `vwmaOpen` value.
plot(vwmaOpen, "VWMA", color = DISPLAY_COLOR, linewidth = 2)
```

## ​for​ loops (cont. 4)

Note that:
- The script uses the loop’s counter (i) to within the [history-referencing operator](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) to retrieve past values of the vwmaOpen series. It also uses the counter to determine the location of each [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) drawing.
- The loop in this example decreases the counter by one on each iteration because the final counter value in the loop’s header (1) is less than the starting value (lookbackInput).

Programmers can use [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loops to iterate through [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), such as [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) and [matrices](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md). The loop’s counter can serve as an index for retrieving or modifying a collection’s contents. For example, this code block uses [array.get()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.get) inside a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop to successively retrieve elements from an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array):

```
int lastIndex = array.size(myArray) - 1
for i = 0 to lastIndex
   element = array.get(i)
```
