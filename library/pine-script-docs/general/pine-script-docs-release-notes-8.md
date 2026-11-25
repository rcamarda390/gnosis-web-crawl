---
title: "Release notes: April 2026 (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: April 2026 (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-7.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-9.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: April 2026 (cont. 2).

## April 2026 (cont. 2)

The Pine Editor’s settings include a new “Use word wrap by default” checkbox. If selected, the Pine Editor automatically applies word wrapping when the user creates a new script, opens an existing script, or reopens the editor. The user can deactivate or reactivate word wrap for the current editor session at any time by using the Alt + Z/Option + Z hotkey or the “Toggle Word Wrap” option in the command palette.

#### Sorting UDT collections

The [array.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.sort), [array.sort_indices()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.sort_indices), and [matrix.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.sort) functions can now sort [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) and [matrices](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) that store IDs of [user-defined types (UDTs)](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). These functions sort UDT collections by comparing values from one of the “int”, “float”, or “string” fields in the [objects](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md) referenced by their elements.

The new sort_field parameter specifies which object field a call to these functions compares to sort a UDT collection. It accepts either a “const int” or “const string” argument:
- A “const int” argument specifies a field by its field index, where a value of 0 (the default) refers to the first field in the [type declaration](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).
- A “const string” argument specifies a field by its assigned name.

For example:

## April 2026 (cont. 3)

```
//@version=6
indicator("Sorting UDT collections demo")

//@type  A custom type for creating objects that store "float", "int", and "string" data.
type Data
    float  price     // Field index 0.
    int    timestamp // Field index 1.
    string note      // Field index 2.

//@function Create a formatted string representation of an array of `Data` IDs.
repr(array<Data> this) =>
    string result = "\n[\n"
    for data in this
        result += str.format(
            "(price: {0,number,0.000}, timestamp: {1,number,0}, note: {2}),\n",
            data.price, data.timestamp, data.note
        )
    result := str.replace(str.substring(result, 0, str.length(result) - 2), "[ ", "[") + "\n]"

if barstate.islastconfirmedhistory
    //@variable References an array of `Data` objects representing data from a specific timeframe.
    array<Data> reqData = array.new<Data>(1, Data.new(hl2, time, timeframe.period))
    //@variable The typical number of seconds in the chart's timeframe.
    int tfSeconds = timeframe.in_seconds()
    //@variable References an array of timeframe strings.
    array<string> timeframes = array.from(
        timeframe.from_seconds(tfSeconds * 2), timeframe.from_seconds(tfSeconds * 8),
        timeframe.from_seconds(tfSeconds * 4)
    )

    // Request a `Data` object for each timeframe and push the object's ID into the `reqData` array.
    for tf in timeframes
        reqData.push(request.security("", tf, Data.new(hl2, time, timeframe.period)))

    // Log a message showing the unsorted array's structure.
    log.info("Unsorted" + repr(reqData))

    //#region Display the structure of the array after sorting it using each field.

    // First, let's sort the `reqData` array using the default `sort_field` argument (0) and log the result.
    // The default value refers to the *first field* listed in the `Data` type declaration (`price`).
    array.sort(reqData)
    log.info("Sorted using field 0 ('price')" + repr(reqData))

    // Next, let's sort the array using the field named `timestamp` (at index 1) and log the result.
    reqData.sort(sort_field = "timestamp")
    log.info("Sorted using field named 'timestamp' (index 1)" + repr(reqData))

    // Lastly, let's sort the array using the field at index 2 (`note`) and log the result.
    reqData.sort(sort_field = 2)
    log.info("Sorted using field 2 ('note')" + repr(reqData))
    //#endregion
```
