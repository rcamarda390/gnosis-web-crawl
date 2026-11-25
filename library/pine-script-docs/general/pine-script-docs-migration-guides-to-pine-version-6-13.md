---
title: "To Pine Script® version 6: No history for literal values"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use To Pine Script® version 6: No history for literal values."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6-12.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6-14.md
---

# To Pine Script® version 6

> Source: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use To Pine Script® version 6: No history for literal values.

## No history for literal values

The history-referencing operator [] can no longer be used with literal values or built-in constants.

In v5, the history-referencing operator [] can be used with built-in constants, such as true and color.red, and with literals, which are raw values used directly in a script that are not stored as variables, such as 6 or "myString", etc.

However, referencing the history of a literal is usually redundant, because by definition every literal represents a fixed value. The only exception where the returned historic value may vary is if the historical offset points to a non-existent bar, in which case referencing the historic literal value returns [na](https://www.tradingview.com/pine-script-reference/v6/#var_na).

```
//@version=5
indicator("History-referencing on literals demo")

// These lines all use history-referencing on literals, which works in v5, but is not really useful to do here.
plot(6[1], "6[1]", linewidth = 3)
bgcolor(true[10] ? color.orange[3] : na)
if barstate.islastconfirmedhistory
    // Since "string literal" is only defined in the last bar scope, history-referencing here returns `na`.
    labelText = "string literal"[20]
    label.new(bar_index - 3, 3, labelText + ", more text", textcolor = color.white, size = size.large)
    // Label output will only show ", more text" in v5, since `labelText` is `na`.

// In v6, using any history-referencing on literals or built-in constants causes an error.
```

In Pine v6, you can no longer use the history-referencing operator [] on literals or built-in constants. Trying to do so triggers a compilation error.

Fix: Remove any [] operators used with literals or constants.

## No history for literal values (cont. 1)

```
//@version=6
indicator("History-referencing on literals demo")

// We no longer use history-referencing on literals in v6.
plot(6, "6", linewidth = 3)
bgcolor(true ? color.orange : na)
if barstate.islastconfirmedhistory
    labelText = "string literal"
    label.new(bar_index - 3, 3, labelText + ", more text", textcolor = color.white, size = size.large)
    // Label output shows "string literal, more text" in v6, since `labelText` is defined without history-referencing anymore.
```

## History of UDT fields

The history-referencing operator [] can no longer be used directly on fields of user-defined types.

In v5, you can use the history-referencing operator [] on the fields from [objects](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md) of [user-defined types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). While this does not cause any compilation errors, the behavior itself is erroneous.

For example, the script below draws an arrow [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) on each bar and displays its percentage increase/decrease. The label style, color, and text are set based on a bar’s direction (close > open). The script defines a [UDT](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md) LblSettings to initialize an object on each bar that stores these settings. On the last bar, it draws a [table](https://www.tradingview.com/pine-script-reference/v6/#type_table) cell that displays the arrow direction and percentage difference from 10 bars back. In v5, we could use the history-referencing operator [] on the required LblSettings fields directly:
