---
title: "Type system: Copies vs. shared references (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: Copies vs. shared references (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-42.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-44.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: Copies vs. shared references (cont. 2).

## Copies vs. shared references (cont. 2)

```
//@version=6
indicator("Shared object references demo")

if barstate.islastconfirmedhistory
    // Create a new label and assign its reference to a variable.
    label myLabel1 = label.new(bar_index, 0, "First label", color = color.green, size = size.large)
    // Initialize a second variable using the `myLabel1` variable.
    // This variable declaration *does not* copy the label referenced by `myLabel1`; it only copies that variable's
    // *reference* to the new variable.
    label myLabel2 = myLabel1

    // Change the color of the label referenced by `myLabel1`.
    label.set_color(myLabel1, color.red)
    // Update the style and text of the label referenced by `myLabel2`.
    // Because both variables refer to the *same object*, all the label changes affect that one object,
    // regardless of which variable the script uses in the `label.set_*()` calls.
    label.set_style(myLabel2, label.style_label_up)
    label.set_text(myLabel2, "Second label")
```

Most reference types, including [user-defined types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), feature a built-in *.copy() function. This function creates a new, independent object that contains the same data as the original object, and that new object has a unique reference. The script can modify the copied object’s data without directly affecting the original.

In the following example, we changed the previous script to initialize myLabel2 using the expression label.copy(myLabel1), which creates an independent copy of the label referenced by myLabel1 and returns a new reference. Now, myLabel1 and myLabel2 refer to two separate labels, and changes to the label referenced by one of the variables do not affect the other:

## Copies vs. shared references (cont. 3)

```
//@version=6
indicator("Copied objects demo")

if barstate.islastconfirmedhistory
    // Create a new label and assign its reference to a variable.
    label myLabel1 = label.new(bar_index, 0, "First label", color = color.green, size = size.large)
    // Initialize a second variable using `label.copy(myLabel1)`. This variable now references an independent copy
    // of the initial label instead of pointing to the same object as `myLabel1`, and the script now displays two labels
    // on the chart.
    label myLabel2 = label.copy(myLabel1)

    // Now that `myLabel2` refers to a different `label` object than `myLabel1`, this call does not affect that object.
    label.set_color(myLabel1, color.red)
    // Likewise, these two calls do not affect the label referenced by `myLabel1`.
    label.set_style(myLabel2, label.style_label_up)
    label.set_text(myLabel2, "Second label")
```

NoteThe *.copy() function creates a shallow copy of an object, not a deep copy. If a script uses this function to copy a [collection](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) or [UDT](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) instance that stores other object references, the contents of the copied instance refer to the same objects as the original instance. See the [Copying objects](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md) section of the [Objects](https://www.tradingview.com/pine-script-docs/language/language/objects/) page for more information.
