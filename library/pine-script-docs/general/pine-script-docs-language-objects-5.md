---
title: "Objects: Copying objects (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/objects
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Objects: Copying objects (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-objects.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-objects-4.md
---

# Objects

> Source: https://www.tradingview.com/pine-script-docs/language/objects · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Objects: Copying objects (cont. 2).

## Copying objects (cont. 2)

```
//@version=6
indicator("Shallow Copy")

type InfoLabel
    string info
    label  lbl

method set(InfoLabel this, int x = na, int y = na, string info = na) =>
    if not na(x)
        this.lbl.set_x(x)
    if not na(y)
        this.lbl.set_y(y)
    if not na(info)
        this.info := info
        this.lbl.set_text(this.info)

var parent  = InfoLabel.new("", label.new(0, 0))
var shallow = parent.copy()

parent.set(bar_index, 0, "Parent")
shallow.set(bar_index, 1, "Shallow Copy")
```

To produce a deep copy of an object with all of its special type fields pointing to independent instances, we must explicitly copy those fields as well.

In this example, we have defined a deepCopy() method that instantiates a new InfoLabel object with its lbl field pointing to a copy of the original's field. Changes to the deep copy's lbl field will not affect the parent object, as it points to a separate instance:

```
//@version=6
indicator("Deep Copy")

type InfoLabel
    string info
    label  lbl

method set(InfoLabel this, int x = na, int y = na, string info = na) =>
    if not na(x)
        this.lbl.set_x(x)
    if not na(y)
        this.lbl.set_y(y)
    if not na(info)
        this.info := info
        this.lbl.set_text(this.info)

method deepCopy(InfoLabel this) =>
    InfoLabel.new(this.info, this.lbl.copy())

var parent = InfoLabel.new("", label.new(0, 0))
var deep   = parent.deepCopy()

parent.set(bar_index, 0, "Parent")
deep.set(bar_index, 1, "Deep Copy")
```

## Shadowing

To avoid potential conflicts in the eventuality where namespaces added to Pine Script in the future would collide with UDT names in existing scripts; as a rule, UDT names shadow the language's namespaces. For example, a UDT can have the same name as some built-in types, such as [line](https://www.tradingview.com/pine-script-reference/v6/#type_line) or [table](https://www.tradingview.com/pine-script-reference/v6/#type_table).

However, scripts cannot use the following keywords for [fundamental types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) as names for UDTs: [int](https://www.tradingview.com/pine-script-reference/v6/#type_int), [float](https://www.tradingview.com/pine-script-reference/v6/#type_float), [string](https://www.tradingview.com/pine-script-reference/v6/#type_string), [bool](https://www.tradingview.com/pine-script-reference/v6/#type_bool), and [color](https://www.tradingview.com/pine-script-reference/v6/#type_color).

[

Previous

#### User-defined functions](/pine-script-docs/language/user-defined-functions)[

Next

#### Enums](/pine-script-docs/language/enums)

## On this page[

- Overview](#objects)[
- Introduction](#introduction)[
- Creating objects](#creating-objects)[
- Changing field values](#changing-field-values)[
- Collecting objects](#collecting-objects)[
- Copying objects](#copying-objects)[
- Shadowing](#shadowing)
