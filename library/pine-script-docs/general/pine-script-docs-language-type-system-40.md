---
title: "Type system: Modifying variables vs. objects (cont. 5)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: Modifying variables vs. objects (cont. 5)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-39.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-41.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: Modifying variables vs. objects (cont. 5).

## Modifying variables vs. objects (cont. 5)

For example, the script below declares a persistent “int” variable named counter in the global scope. Then, it uses the [+=](https://www.tradingview.com/pine-script-reference/v6/#op_+=) and [:=](https://www.tradingview.com/pine-script-reference/v6/#op_:=) operators inside nested [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) statements to update the variable’s assigned value based on cyclic occurrences of a pseudorandom condition:

```
//@version=6
indicator("Modifying global variables in conditional structures demo")

//@variable The number of conditions that occur before the counter value resets.
int cycleSizeInput = input.int(10, "Cycle size", 1)

//@variable A persistent global variable for counting occurrences of a condition in cycles.
var int counter = 0

// Logic to update `counter` based on a pseudorandom condition.
if math.random() < 0.5
    // Increase the `counter` value by one when the condition occurs.
    counter += 1
    // Reset the `counter` value to 1 if it exceeds the value of `cycleSizeInput`.
    if counter > cycleSizeInput
        counter := 1

// Plot the `counter` value.
plot(counter, "Counter value")
```

By contrast, user-defined functions and methods cannot use the reassignment or compound assignment operators on global variables, because variables declared outside a [function scope](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) cannot accept different values or references during the execution of a function call. Consequently, functions and methods cannot modify the data associated with global variables of [value types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).

NoteThe same limitation applies to function parameters. Function definitions cannot contain reassignment or compound assignment operations that modify declared parameters, because the arguments for those parameters cannot change while a function call executes.

## Modifying variables vs. objects (cont. 6)

Below, we edited the previous script to demonstrate this limitation. The following script version defines an updateCounter() function that attempts to modify the global counter variable from inside its scope using the same [+=](https://www.tradingview.com/pine-script-reference/v6/#op_+=) and [:=](https://www.tradingview.com/pine-script-reference/v6/#op_:=) operations as the example above. However, because the variable exists outside the function’s definition, the function cannot change its value. As such, a compilation error occurs:

```
//@version=6
indicator("Cannot modify global variables in functions demo")

//@variable The number of conditions that occur before the counter value resets.
int cycleSizeInput = input.int(10, "Cycle size", 1)

//@variable A persistent global variable for counting occurrences of a condition in cycles.
var int counter = 0

//@function Attempts to increment and cyclically reset the `counter` variable based on a pseudorandom condition.
//          This function *does not* compile, because modifying global variables in function scopes is *not allowed*.
updateCounter() =>
    if math.random() < 0.5
        // Attempting to increment `counter` causes a compilation error.
        // The variable's value *cannot change* during the execution of an `updateCounter()` call.
        counter += 1
        if counter > cycleSizeInput
            // Reassigning the `counter` variable causes the same error.
            counter := 1

updateCounter() // This call does not work.

plot(counter, "Counter value")
```
