---
title: "Loops: Looping through arrays (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/loops
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Loops: Looping through arrays (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-16.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-18.md
---

# Loops

> Source: https://www.tradingview.com/pine-script-docs/language/loops · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Loops: Looping through arrays (cont. 2).

## Looping through arrays (cont. 2)

```
//@version=6
indicator("`for element in array` demo", "Intrabar strength")

//@variable A valid timeframe closest to one-tenth of the current chart's timeframe, "1" if the timeframe is too small.
var string lowerTimeframe = timeframe.from_seconds(math.max(int(timeframe.in_seconds() / 10), 60))
//@variable An array of intrabar `hl2` prices calculated from the `lowerTimeframe`.
array<float> intrabarPrices = request.security_lower_tf("", lowerTimeframe, hl2)

//@variable The excess trend strength of `intrabarPrices`.
float strength = 0.0

// Loop directly through the `intrabarPrices` array. Each iteration's `price` represents an array element.
for price in intrabarPrices
    // Subtract 1 from the `strength` if the retrieved `price` is above the current bar's `close` price.
    if price > close
        strength -= 1
    // Add 1 to the `strength` if the retrieved `price` is below the current bar's `close` price.
    else if price < close
        strength += 1

//@variable Is `color.teal` when the `strength` is positive, `color.maroon` otherwise.
color strengthColor = strength > 0 ? color.teal : color.maroon

// Plot the `strength` as columns colored by the `strengthColor`.
plot(strength, "Intrabar strength", strengthColor, 1, plot.style_columns)
```

The [second form](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) of the [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop is a convenient solution when a script’s calculations require accessing each element and corresponding index within an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array):

```
for [index, element] in myArray
```

## Looping through arrays (cont. 3)

For example, suppose we want to display a numerated list of [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) elements within a [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) while excluding values at specific indices. We can use the second form of the [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop structure to accomplish this task. The simple script below declares a stringArray variable that references an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) of predefined “string” values. On the last historical bar, the script uses a [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop to access each index and element in the stringArray to construct the labelText, which it uses in a [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new) call after the loop ends:

```
//@version=6
indicator("`for [index, item] in array` demo", "Array numerated output")

//@variable An array of "string" values to display as a numerated list.
var array<string> stringArray = array.from("First", "Second", "Third", "Before Last", "Last")

if barstate.islastconfirmedhistory
    //@variable A "string" modified within a loop to display within the `label`.
    string labelText = "Array values: \n"
    // Loop through the `stringArray`, accessing each `index` and corresponding `element`.
    for [index, element] in stringArray
        // Skip the third `element` (at `index == 2`) in the `labelText`. Include an "ELEMENT SKIPPED" message instead.
        if index == 2
            labelText += "-- ELEMENT SKIPPED -- \n"
            continue
        labelText += str.tostring(index + 1) + ": " + element + "\n"
    // Display the `labelText` within a `label`.
    label.new(
         bar_index, 0, labelText, textcolor = color.white, size = size.huge,
         style = label.style_label_center, textalign = text.align_left
     )
```
