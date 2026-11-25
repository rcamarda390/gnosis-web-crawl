---
title: "User-defined functions: Function scopes (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/user-defined-functions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use User-defined functions: Function scopes (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-15.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-17.md
---

# User-defined functions

> Source: https://www.tradingview.com/pine-script-docs/language/user-defined-functions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use User-defined functions: Function scopes (cont. 1).

## Function scopes (cont. 1)

The only way for the script to use the function’s code is to execute a function call. Additionally, because the code in the function definition is inaccessible to other scopes, the script can declare separate variables in other parts of the code with the same identifiers as the function’s local variables and parameters. For example, the following script executes a call to the myFun() function and assigns its returned value to a new, global variable also named result. The [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) call in this script does not cause an error, because only the global result variable is available to that call:

```
//@version=6
indicator("Function variable vs. global variable demo")

//@function Multiplies `x` by a pseudorandom value and returns the result.
myFun(float x = 10) =>
    // This variable belongs to the function definition; other scopes cannot access it.
    float result = math.random() * x

// This variable stores the result returned by a `myFun()` call.
// Although it shares the same name as the variable in `myFun()`, it is a completely separate variable declared
// in the global scope, after the function definition.
float result = myFun()

// This `plot()` call does not cause an error, because `result` refers to the *global* variable.
plot(result, "Global `result` series", linewidth = 3)
```

All local scopes in a script, including the scope of a function definition, are embedded into the script’s global scope. Therefore, while the global scope cannot access any variables within a function’s scope, the function can access any global variables declared above its definition.

For instance, the following script declares a globalVar variable before defining the myFun() function, then uses that variable in the function’s body. This script compiles successfully, because the function definition has access to any global variables declared before its location in the code:

## Function scopes (cont. 2)

```
//@version=6
indicator("Global variables in functions demo")

//@variable A global variable that holds a pseudorandom value.
var float globalVar = math.random()

//@function Multiplies `x` by a pseudorandom value, adds the value of `globalVar`, then returns the result.
//          This function can use `globalVar` in its body because the script declares the variable *first*.
myFun(float x = 10) =>
    math.random() * x + globalVar

// Assign the result of a default `myFun()` call to a new variable. The call uses `globalVar` internally.
float result = myFun()

// Plot the `result` series.
plot(result, "`result` series", color.teal, 3)
```

It’s important to note that all global variables used in a function’s body cannot change their assigned values or references during any execution of a function call. Therefore, although user-defined functions can access some global variables, they cannot modify those variables using the reassignment or compound assignment [operators](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md). Similarly, a function cannot reassign its declared parameters, because the parameters of each function call must always hold the same values or references passed to them from the scope where that call occurs.

The example script below demonstrates this limitation. It declares a global variable named counter with an initial value of 0. Then, it defines an increment() function that uses the [+=](https://www.tradingview.com/pine-script-reference/v6/#op_+=) operator to change the counter variable’s assigned value, causing a compilation error:
