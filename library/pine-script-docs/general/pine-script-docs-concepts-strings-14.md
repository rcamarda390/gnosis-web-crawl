---
title: "Strings: Custom representations (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strings
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings: Custom representations (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-13.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-15.md
---

# Strings

> Source: https://www.tradingview.com/pine-script-docs/concepts/strings · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings: Custom representations (cont. 1).

## Custom representations (cont. 1)

```
//@version=6
indicator("Custom representations demo", overlay = true)

//@variable The "color" value to color the label and convert to a string.
color colorInput = input.color(#00897b)

//@function Constructs a formatted string containing the color's R, G, B, and T components.
rgbtString(color value) =>
    str.format("color (R: {0}, G: {1}, B: {2}, T: {3})", color.r(value), color.g(value), color.b(value), color.t(value))

//@variable Constructs a string containing the color's hexadecimal RGBA representation.
hexString(color value) =>
    //@variable An array of hexadecimal characters formed by splitting a string.
    var array<string> chars = str.split("0123456789abcdef", "")
    // Get the R, G, and B channel values from the `value`.
    int r = int(color.r(value))
    int g = int(color.g(value))
    int b = int(color.b(value))
    //@variable The A (alpha) channel value (opposite of transparency), scaled to the range [0, 255].
    int a = int((100 - color.t(value)) * 255 / 100)
    //@variable A formatted string combining hex codes for the R, G, B, and A channels.
    string result = str.format(
         "#{0}{1}{2}{3}{4}{5}{6}{7}",
         chars.get(int(r / 16)), chars.get(r % 16),
         chars.get(int(g / 16)), chars.get(g % 16),
         chars.get(int(b / 16)), chars.get(b % 16),
         chars.get(int(a / 16)), chars.get(a % 16)
     )

if barstate.islastconfirmedhistory
    //@variable A formatted string containing the results of `rgbtString()` and `hexString()`.
    string labelText = str.format("{0}\n{1}", rgbtString(colorInput), hexString(colorInput))
    //@variable A label displaying the `labelText`. The script displays this object's properties in the Pine Logs pane.
    label displayLabel = label.new(
         bar_index, high, labelText, color = colorInput, textcolor = color.white, size = 36
     )
    // Log a custom representation of the `displayLabel` in the Pine Logs pane.
    log.info(
         "\nlabel object\nx: {0,number,#}\ny: {1,number,#.#####}\ntext: {2}",
         displayLabel.get_x(), displayLabel.get_y(), displayLabel.get_text()
     )
```

## Custom representations (cont. 2)

Note that:
- Not all special types have retrievable properties. For instance, scripts cannot retrieve information from [polylines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) or [tables](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md). To create strings for these types, track the data used in their creation with separate variables, then format the values of those variables into strings.
- For an example of creating strings from the field values of user-defined types, see the [Debugging objects of UDTs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) section of the [Debugging](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) page.

## Modifying strings

Several str.*() functions provide simplified ways to modify the character sequence from a “string” value, including [str.replace()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.replace), [str.replace_all()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.replace_all), [str.upper()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.upper), [str.lower()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.lower), [str.trim()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.trim), and [str.repeat()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.repeat).

Programmers can use these functions to create copies of strings with replaced character sequences, modified letter cases, trimmed whitespaces, or repeated character patterns.
