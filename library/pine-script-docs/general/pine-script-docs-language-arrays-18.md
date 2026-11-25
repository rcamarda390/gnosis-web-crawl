---
title: "Arrays: Sorting (cont. 8)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/arrays
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Arrays: Sorting (cont. 8)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-17.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-19.md
---

# Arrays

> Source: https://www.tradingview.com/pine-script-docs/language/arrays · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Arrays: Sorting (cont. 8).

## Sorting (cont. 8)

```
//@version=6
indicator("Sorting UDT arrays demo")

//@type  A custom type for creating objects that store "float", "string", and "int" values.
type myType
    float  field0 // This field's index is 0.
    string field1 // This field's index is 1.
    int    field2 // This field's index is 2.

//@variable A string to indicate whether the script specifies sorting fields by index or name.
string specifyInput = input.string("Index", "Specify a field using its", ["Index", "Name"])
//@variable The index of the field to use for sorting if the `specifyInput` value is `"Index"`.
int indexInput = input.int(0, "Field index", 0, 2, active = specifyInput == "Index")
//@variable The name of the field to use for sorting if the `specifyInput` value is `"Name"`.
string nameInput = input.string("field0", "Field name", ["field0", "field1", "field2"], active = specifyInput == "Name")

if barstate.islastconfirmedhistory
    //@variable References an array that stores the IDs of `myType` objects.
    array<myType> udtArray = array.from(
        myType.new(field0 = 2.0, field1 = "D", field2 = 1), myType.new(field0 = 1.0, field1 = "E", field2 = 2),
        myType.new(field0 = 3.0, field1 = "C", field2 = 3), myType.new(field0 = 5.0, field1 = "A", field2 = 4),
        myType.new(field0 = 4.0, field1 = "B", field2 = 5)
    )
    // Sort the array in ascending order. Use the field at the specified index if the `specifyInput` value is `"Index"`.
    if specifyInput == "Index"
        switch indexInput
            0 => udtArray.sort(sort_field = 0)
            1 => udtArray.sort(sort_field = 1)
            2 => udtArray.sort(sort_field = 2)
    // Otherwise, sort using the field with the specified name.
    else
        switch nameInput
            "field0"  => udtArray.sort(sort_field = "field0")
            "field1"  => udtArray.sort(sort_field = "field1")
            "field2"  => udtArray.sort(sort_field = "field2")

    //@variable A string representing the structure of the sorted array.
    string displayStr = switch specifyInput
        "Index" => str.format("Sorted using field at index {0}\n\n[", indexInput)
        =>         str.format("Sorted using field named ''{0}''\n\n[",    nameInput)

    // Concatenate formatted strings to represent the array's structure.
    for [i, id] in udtArray
        displayStr += str.format(
            " (field0: {0,number,0.0}, field1: {1}, field2: {2}),\n",
            id.field0, id.field1, id.field2
        )
    // Adjust the final result to align enclosing brackets.
    displayStr := str.replace(str.substring(displayStr, 0, str.length(displayStr) - 2), "[ ", "[") + "]"
    // Display the final string's text in a label.
    label.new(
        bar_index, 0, displayStr, style = label.style_label_center, size = 30,
        textalign = text.align_left, text_font_family = font.family_monospace
    )
```

## Sorting (cont. 9)

Note that:
- The sort_field parameter accepts only values that have the “const” [qualifier](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md); it cannot accept values qualified as “input”, “simple”, or “series”. Therefore, to sort the array using an input-specified field, this script uses a separate [array.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.sort) call for each input combination.

It’s important to emphasize that the [array.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.sort) and [array.sort_indices()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.sort_indices) functions can sort UDT arrays only by referencing object fields of the type “int”, “float”, or “string”. They cannot sort elements using fields of any other type.

For example, the following script declares a custom myColor type whose first field is of the type “color”. It creates an array of myColor IDs, then attempts to sort the array using an [array.sort()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.sort) call. The call does not include a sort_field argument, so it references each object’s first field, which is incompatible with the sorting algorithm. Consequently, a compilation error occurs:
