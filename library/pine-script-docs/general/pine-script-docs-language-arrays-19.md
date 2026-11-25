---
title: "Arrays: Sorting (cont. 10)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/arrays
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Arrays: Sorting (cont. 10)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-18.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-20.md
---

# Arrays

> Source: https://www.tradingview.com/pine-script-docs/language/arrays · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Arrays: Sorting (cont. 10).

## Sorting (cont. 10)

```
//@version=6
indicator("Incompatible sorting field demo", overlay = true)

//@type  A custom type for creating objects that contain color information.
type myColor
    color c // Index 0.
    float r // Index 1.
    float g // Index 2.
    float b // Index 3.

//@function Creates a new `myColor` instance with pseudorandom field values.
randColor() =>
    color c = color.rgb(math.random(0, 128), math.random(128, 255), math.random(128, 255))
    myColor.new(c = c, r = color.r(c), g = color.g(c), b = color.b(c))

//@variable References an array of `myColor` IDs.
var array<myColor> arr = array.new<myColor>()

if barstate.isfirst
    // Populate the array with 10 `myColor` IDs.
    for i = 1 to 10
        arr.push(randColor())

    // Call `array.sort()` using the default `sort_field` argument (0).
    // This call causes a *compilation error*, because the `array.sort()` function cannot sort "color" values.
    arr.sort()

//@variable The index of the array element to retrieve.
int ind = nz(int(math.round(9 * (close - low) / (high - low))))

//@variable The `myColor` ID stored at index `ind`.
myColor id = arr.get(ind)

// Color the bar using the `id.c` value.
barcolor(id.c)
```

To resolve the error, we can either rearrange the type declaration to list one of the type’s “float” fields as the first one, or include a sort_field argument in the [array.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.sort) call to specify one of those fields. For example:

## Sorting (cont. 11)

```
//@version=6
indicator("Changing first field demo", overlay = true)

//@type  A custom type for creating objects that contain color information.
type myColor
    float g // Moved to index 0.
    color c // Moved to index 1.
    float r // Moved to index 2.
    float b // Moved to index 3.

//@function Creates a new `myColor` instance with pseudorandom field values.
randColor() =>
    color c = color.rgb(math.random(0, 128), math.random(128, 255), math.random(128, 255))
    myColor.new(c = c, r = color.r(c), g = color.g(c), b = color.b(c))

//@variable References an array of `myColor` IDs.
var array<myColor> arr = array.new<myColor>()

if barstate.isfirst
    // Populate the array with 10 `myColor` IDs.
    for i = 1 to 10
        arr.push(randColor())

    // This call does *not* cause an error, because the default `sort_field` argument now refers
    // to the type's `g` field ("float").
    arr.sort()

//@variable The index of the array element to retrieve.
int ind = nz(int(math.round(9 * (close - low) / (high - low))))

//@variable The `myColor` ID stored at index `ind`.
myColor id = arr.get(ind)

// Color the bar using the `id.c` value.
barcolor(id.c)
```

## Sorting (cont. 12)

The [array.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.sort) and [array.sort_indices()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.sort_indices) functions can sort UDT arrays whose referenced objects have “int”, “float”, or “string” fields that contain [na values](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). However, these functions cannot sort UDT arrays that contain [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) elements. In a UDT array, an [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) element represents a nonexistent ID, meaning that there is no associated object that contains the field required for sorting. Consequently, attempting to sort a UDT array with one or more [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) elements causes a runtime error.

For example, the script below declares a type named Number with a single “float” field named value. On the last historical bar, it creates an array containing multiple Number IDs, two of which are [na](https://www.tradingview.com/pine-script-reference/v6/#var_na). Calling [array.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.sort) to rearrange that array causes an error, because the [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) elements in the array do not refer to valid Number objects:
