---
title: "Objects"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/objects
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Objects."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-objects-2.md
---

# Objects

> Source: https://www.tradingview.com/pine-script-docs/language/objects · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Objects.

TipThis page contains advanced material. If you’re new to Pine Script®, start by learning about core language components – such as the [type system](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) and [the basics](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) of the [execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) – and explore other, more accessible features before venturing further.

## Introduction

Pine Script objects are instances of user-defined types (UDTs). They are the equivalent of variables containing parts called fields, each able to hold independent values that can be of various types.

Experienced programmers can think of UDTs as methodless classes. They allow users to create custom types that organize different values under one logical entity.

## Creating objects

Before an object can be created, its type must be defined. The [User-defined types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) section of the [Type system](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) page explains how to do so.

Let's define a pivotPoint type to hold pivot information:

```
type pivotPoint
    int x
    float y
    string xloc = xloc.bar_time
```

Note that:
- We use the [type](https://www.tradingview.com/pine-script-reference/v6/#kw_type) keyword to declare the creation of a UDT.
- We name our new UDT pivotPoint.
- After the first line, we create a local block containing the type and name of each field.
- The x field will hold the x-coordinate of the pivot. It is declared as an “int” because it will hold either a timestamp or a bar index of “int” type.
- y is a “float” because it will hold the pivot's price.
- xloc is a field that will specify the units of x: [xloc.bar_index](https://www.tradingview.com/pine-script-reference/v6/#const_xloc%7Bdot%7Dbar_index) or [xloc.bar_time](https://www.tradingview.com/pine-script-reference/v6/#const_xloc%7Bdot%7Dbar_time). We set its default value to [xloc.bar_time](https://www.tradingview.com/pine-script-reference/v6/#const_xloc%7Bdot%7Dbar_time) by using the = operator. When an object is created from that UDT, its xloc field will thus be set to that value.

Now that our pivotPoint UDT is defined, we can proceed to create objects from it. We create objects using the UDT's new() built-in method. To create a new foundPoint object from our pivotPoint UDT, we use:

```
foundPoint = pivotPoint.new()
```

We can also specify field values for the created object using the following:

```
foundPoint = pivotPoint.new(time, high)
```

Or the equivalent:

```
foundPoint = pivotPoint.new(x = time, y = high)
```
