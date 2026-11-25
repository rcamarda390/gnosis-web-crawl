---
title: "Type system: Modifying variables vs. objects (cont. 7)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: Modifying variables vs. objects (cont. 7)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-40.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-42.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: Modifying variables vs. objects (cont. 7).

## Modifying variables vs. objects (cont. 7)

To modify global data from within the scope of a function call, programmers can use global variables of [reference types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) instead of value types in the function’s definition. As explained in the [previous section](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), scripts do not modify objects of these types by reassigning the variables that reference them. Instead, they reassign fields or use setter functions, depending on the type, to update the data that an object stores elsewhere in memory. Therefore, because a variable’s assigned reference does not change after a script modifies an object, functions can change the data associated with global variables of reference types, unlike those of value types.

For example, the script version below declares a [user-defined type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) named Counter with an “int” field named value. Then, it creates a new object of that type with a call to Counter.new(), and assigns the returned reference to a persistent global variable named myCounter. The updateCounter() function in this script uses the [+=](https://www.tradingview.com/pine-script-reference/v6/#op_+=) and [:=](https://www.tradingview.com/pine-script-reference/v6/#op_:=) operators on the value field of the Counter object referenced by the myCounter variable rather than directly reassigning the variable. Although the value field’s assigned value can change during the execution of an updateCounter() call, the global variable itself remains unchanged; it still holds the reference to the same Counter object while the call executes. As a result, the script compiles successfully:

## Modifying variables vs. objects (cont. 8)

```
//@version=6
indicator("Modifying globally referenced objects in functions demo")

//@variable The number of conditions that occur before the counter value resets.
int cycleSizeInput = input.int(10, "Cycle size", 1)

//@type         A custom type for creating objects that store counter data.
//@field value  The counter value, initialized to 0 by default.
type Counter
    int value = 0

//@variable A persistent global variable that holds the reference of a `Counter` object.
var Counter myCounter = Counter.new()

//@function Increments and cyclically resets the `value` field of the object referenced by `myCounter` based on a
//          pseudorandom condition.
//          This function does *not* cause an error, because it does not modify the global variable.
updateCounter() =>
    if math.random() < 0.5
        // Increase the `value` *field* of the `Counter` object referenced by `myCounter` when the condition occurs.
        myCounter.value += 1
        // Reset the `value` field to 1 if it exceeds the value of `cycleSizeInput`.
        if myCounter.value > cycleSizeInput
            myCounter.value := 1

// Modify the object referenced by `myCounter`. This function call works without issue.
updateCounter()

// Plot the value of the object's `value` field, i.e., the condition counter.
plot(myCounter.value, "Counter value")
```
