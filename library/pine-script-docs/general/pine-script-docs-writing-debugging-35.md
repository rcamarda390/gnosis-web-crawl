---
title: "Debugging: Debugging collections (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/debugging
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Debugging: Debugging collections (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-34.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-36.md
---

# Debugging

> Source: https://www.tradingview.com/pine-script-docs/writing/debugging · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Debugging: Debugging collections (cont. 3).

## Debugging collections (cont. 3)

Note that:
- The script calls [log.info()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.info) on confirmed bars and [log.warning()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.warning) on the open bar. Users can [filter](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) the logs by [logging level](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) to inspect confirmed and unconfirmed bars’ logs separately.
- For larger collections whose “string” representations exceed 40,960 characters or cause excessive memory use, programmers can split them into smaller parts and convert them to strings separately. Alternatively, they can inspect [individual elements](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) via the *.get() method or [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loops.

TipIn contrast to [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) and [matrices](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) of numeric values, Boolean values, or strings, [maps](by-subject/pine-script-docs/general/pine-script-docs-language-maps.md) of such types do not have built-in “string” representations. However, programmers can inspect a map’s contents with this technique by using [map.keys()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.keys) and [map.values()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.values) to retrieve key and value arrays, then calling [str.tostring()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.tostring) to convert those arrays to “string” values.

#### Inspecting individual elements

Collections of “color” or non-fundamental types (e.g., [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md)) do not have built-in “string” representations. Consequently, the technique described in the [Displaying collection strings](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) section does not work for them.

## Debugging collections (cont. 4)

To inspect a collection that does not have a built-in “string” format, programmers can retrieve elements individually within [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loops or using methods such as *.get(), then use those elements in custom “string” constructions or other output routines.

Consider the following example, which calculates the ratio of [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) changes to the overall [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) range over lengthInput bars. It plots the resulting osc in a separate pane, and it draws a [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) on the main chart pane each time the variable’s absolute value is 1:

```
//@version=6
indicator("Inspecting individual elements demo")

//@variable The number of bars in the calculation.
int lengthInput = input.int(20, "Length", 2)

//@variable The change in price across `lengthInput` - 1 bars.
float priceChange = ta.change(close, lengthInput - 1)
//@variable The total `close` range over `lengthInput` bars.
float priceRange = ta.range(close, lengthInput)

//@variable The ratio of the `priceChange` to the `priceRange`.
float osc = priceChange / priceRange

//@variable Teal if `osc` is positive, maroon otherwise.
color oscColor = osc > 0 ? color.teal : color.maroon

// Draw a label at the current bar's `bar_index` and `close` displaying `priceChange` when `osc` is 1 or -1.
if math.abs(osc) == 1
    string labelText = str.format("priceChange: {0,number,#.####}", priceChange)
    label.new(bar_index, close, labelText, color = oscColor, textcolor = color.white, force_overlay = true)

// Plot the `osc` using the `oscColor`.
plot(osc, "Oscillator", oscColor, 1, plot.style_area)
```
