---
title: "Arrays: Index 'from' should be less than index 'to'"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/arrays
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Arrays: Index 'from' should be less than index 'to'."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-30.md
---

# Arrays

> Source: https://www.tradingview.com/pine-script-docs/language/arrays · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Arrays: Index 'from' should be less than index 'to'.

## Index 'from' should be less than index 'to'

When two indices are used in functions such as [array.slice()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.slice), the first index must always be smaller than the second one.

## Slice is out of bounds of the parent array

This message occurs whenever the parent array’s size is modified in such a way that it makes the shallow copy created by a slice point outside the boundaries of the parent array. This code will reproduce it because after creating a slice from index 3 to 4 (the last two elements of our five-element parent array), we remove the parent’s first element, making its size four and its last index 3. From that moment on, the shallow copy which is still pointing to the “window” at the parent array’s indices 3 to 4, is pointing out of the parent array’s boundaries:

```
//@version=6
indicator("Slice out of bounds")
a = array.new<float>(5, 0)
b = array.slice(a, 3, 5)
array.remove(a, 0)
c = array.indexof(b, 2)
plot(c)
```

[

Previous

#### Methods](/pine-script-docs/language/methods)[

Next

#### Matrices](/pine-script-docs/language/matrices)

## On this page[

- Overview](#arrays)[
- Introduction](#introduction)[
- Declaring arrays](#declaring-arrays)[
- Using var and varip keywords](#using-var-and-varip-keywords)[
- Reading and writing array elements](#reading-and-writing-array-elements)[
- Looping through array elements](#looping-through-array-elements)[
- Scope](#scope)[
- History referencing](#history-referencing)[
- Inserting and removing array elements](#inserting-and-removing-array-elements)[
- Inserting](#inserting)[
- Removing](#removing)[
- Using an array as a stack](#using-an-array-as-a-stack)[
- Using an array as a queue](#using-an-array-as-a-queue)[
- Negative indexing](#negative-indexing)[
- Calculations on arrays](#calculations-on-arrays)[
- Manipulating arrays](#manipulating-arrays)[
- Concatenation](#concatenation)[
- Joining](#joining)[
- Sorting](#sorting)[
- Sorting arrays of user-defined types](#sorting-arrays-of-user-defined-types)[
- Reversing](#reversing)[
- Copying arrays](#copying-arrays)[
- Shallow copies](#shallow-copies)[
- Deep copies](#deep-copies)[
- Slicing arrays](#slicing-arrays)[
- Searching arrays](#searching-arrays)[
- Error handling](#error-handling)[
- Index xx is out of bounds. Array size is yy](#index-xx-is-out-of-bounds-array-size-is-yy)[
- Cannot call array methods when ID of array is 'na'](#cannot-call-array-methods-when-id-of-array-is-na)[
- Array is too large. Maximum size is 100000](#array-is-too-large-maximum-size-is-100000)[
- Cannot create an array with a negative size](#cannot-create-an-array-with-a-negative-size)[
- Cannot use shift() if array is empty.](#cannot-use-shift-if-array-is-empty)[
- Cannot use pop() if array is empty.](#cannot-use-pop-if-array-is-empty)[
- Index 'from' should be less than index 'to'](#index-from-should-be-less-than-index-to)[
- Slice is out of bounds of the parent array](#slice-is-out-of-bounds-of-the-parent-array)
