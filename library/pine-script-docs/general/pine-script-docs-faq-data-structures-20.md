---
title: "Data structures: How can I debug objects? (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/data-structures
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Data structures: How can I debug objects? (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-data-structures.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-data-structures-19.md
---

# Data structures

> Source: https://www.tradingview.com/pine-script-docs/faq/data-structures · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Data structures: How can I debug objects? (cont. 1).

## How can I debug objects? (cont. 1)

```
//@version=6
indicator("Debugging objects", overlay = true)

// Define the user-defined type.
type openLine
    float price
    int   openTime
    line  level

// @function            Queues a new `arrayElement` at the end of the `id` array and removes
//                      the first element if the array size exceeds the specified `maxSize`.
// @param id            (<any array type>) The array in which the element is queued.
// @param maxSize       (int) The maximum allowed number of elements in the array.
//                      If the array exceeds this size, the first element is removed.
// @param arrayElement  (<array type) The new element to add to the array.
// @returns             (<array type>) The removed element.
arrayQueue(id, int maxSize, value) =>
    id.push(value)
    if id.size() > maxSize
        id.shift()

// @function            Logs detailed information about an open line object for debugging purposes.
// @param ol            (openLine) The open line object to log.
// @returns             (void) Function has no explicit return.
debugOpenLine(openLine ol) =>
    if barstate.isconfirmed
        log.info(
            "\nprice: {0}\nopenTime: {1}\nlevel line coords:\nx1: {2}\ny1: {3}\nx2: {4}\ny2: {5}",
            ol.price, ol.openTime, str.format_time(ol.level.get_x1()), ol.level.get_y1(),
            str.format_time(ol.level.get_x2()), ol.level.get_y2()
        )

// Create an empty `openLine` array.
var openLineArray = array.new<openLine>()

// On session start, create a new `openLine` object and add it to the array.
// Use the custom debug function to print the object's fields to the Pine Logs pane.
if session.isfirstbar_regular
    openLine ol = openLine.new(open, time)
    ol.level := line.new(time, open, time_close("D"), open, xloc.bar_time, color = color.aqua)
    arrayQueue(openLineArray, 4, ol)
    debugOpenLine(ol)
```

[

Previous

#### Alerts](/pine-script-docs/faq/alerts)[

Next

#### Functions](/pine-script-docs/faq/functions)

## On this page[

- What data structures can I use in Pine Script®?](#what-data-structures-can-i-use-in-pine-script)[
- Tuples](#tuples)[
- Arrays](#arrays)[
- Matrices](#matrices)[
- Objects](#objects)[
- Maps](#maps)[
- What’s the difference between a series and an array?](#whats-the-difference-between-a-series-and-an-array)[
- How do I create and use arrays in Pine Script?](#how-do-i-create-and-use-arrays-in-pine-script)[
- What’s the difference between an array declared with or without var?](#whats-the-difference-between-an-array-declared-with-or-without-var)[
- What are queues and stacks?](#what-are-queues-and-stacks)[
- How can I perform operations on all elements in an array?](#how-can-i-perform-operations-on-all-elements-in-an-array)[
- What’s the most efficient way to search an array?](#whats-the-most-efficient-way-to-search-an-array)[
- Checking if a value is present in an array](#checking-if-a-value-is-present-in-an-array)[
- Finding the position of an element](#finding-the-position-of-an-element)[
- Binary search](#binary-search)[
- How can I debug arrays?](#how-can-i-debug-arrays)[
- Plotting](#plotting)[
- Using labels](#using-labels)[
- Using label tooltips](#using-label-tooltips)[
- Using tables](#using-tables)[
- Using Pine Logs](#using-pine-logs)[
- Can I use matrices or multidimensional arrays in Pine Script?](#can-i-use-matrices-or-multidimensional-arrays-in-pine-script)[
- How can I debug objects?](#how-can-i-debug-objects)
