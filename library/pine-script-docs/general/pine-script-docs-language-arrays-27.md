---
title: "Arrays: Slicing arrays (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/arrays
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Arrays: Slicing arrays (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-26.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-28.md
---

# Arrays

> Source: https://www.tradingview.com/pine-script-docs/language/arrays · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Arrays: Slicing arrays (cont. 2).

## Slicing arrays (cont. 2)

```
//@version=6
indicator("Slicing demo")

//@function Creates a table row to display information about a main array and its slice.
method makeRow(table this, int row, string note, array<int> main, array<int> slice) =>
    this.cell(0, row, note, text_color = chart.fg_color)
    this.cell(
        1, row, str.format("Main: {0}\n\nSlice: {1}", main, slice),
        text_color = chart.fg_color, text_halign = text.align_left
    )

if barstate.islastconfirmedhistory
    //@variable References an array of integers.
    array<int> mainArray = array.from(1, 2, 3, 4, 5, 6, 7)
    //@variable References a slice of the original array from index 1 to index 3 (index 4 is not included).
    array<int> slice = array.slice(mainArray, 1, 4)

    // Initialize the display table and populate its first row.
    table displayTable = table.new(position.middle_center, 2, 10, border_color = chart.fg_color, border_width = 1)
    displayTable.makeRow(0, "Initial arrays", mainArray, slice)

    //#region
    // Any changes that affect the original array's elements at indices 1 through 3 directly affect the
    // contents of the slice.

    // Adding or removing elements in the main array changes the elements in the slice's range.
    mainArray.unshift(0)
    displayTable.makeRow(1, "Insert a new element at the start of the main array", mainArray, slice)
    mainArray.remove(2)
    displayTable.makeRow(2, "Remove the main array element at index 2", mainArray, slice)
    // If the original array no longer contains elements in the slice's range, the size of the slice reduces.
    for i = 1 to 6
        mainArray.pop()
    displayTable.makeRow(3, "Reduce the main array to one element", mainArray, slice)
    // The slice's size increases again for each element added to the original array in the required index range.
    for i = 1 to 7
        mainArray.push(i)
    displayTable.makeRow(4, "Push 7 new elements into the main array", mainArray, slice)
    //#endregion

    //#region
    // Modifying the contents of the slice directly modifies the original array's elements in the index range
    // covered by the slice.

    // Updating the first element in the slice changes the element at index 2 in the original array.
    slice.set(0, -1)
    displayTable.makeRow(5, "Update the first element in the slice", mainArray, slice)
    // Inserting an element into the slice increases its index range and adds a new element to the original array.
    slice.push(-3)
    displayTable.makeRow(6, "Add a new element to the end of the slice", mainArray, slice)
    // Removing an element from the slice removes the same element from the original array.
    slice.shift()
    displayTable.makeRow(7, "Remove the slice's first element", mainArray, slice)
    // Rearranging the slice also rearranges the original array's elements in the covered range.
    slice.sort(order.descending)
    displayTable.makeRow(8, "Sort the slice in descending order", mainArray, slice)
    //#endregion

    // Reassigning the `mainArray` variable does not affect the slice. The slice continues referencing the original
    // array's elements, while the `mainArray` variable now references a completely separate array.
    mainArray := array.new<int>(5, 1)
    displayTable.makeRow(9, "Assign a new array ID to `mainArray`", mainArray, slice)
```
