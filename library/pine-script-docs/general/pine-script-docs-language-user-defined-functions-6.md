---
title: "User-defined functions: Functions that return multiple results"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/user-defined-functions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use User-defined functions: Functions that return multiple results."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions-7.md
---

# User-defined functions

> Source: https://www.tradingview.com/pine-script-docs/language/user-defined-functions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use User-defined functions: Functions that return multiple results.

## Functions that return multiple results

Sometimes, a function must perform multiple calculations and return separate results for each one. Programmers can write functions that return multiple values or references by using a [tuple](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) as the final statement in the function’s body. A tuple is a comma-separated list of expressions enclosed in square brackets ([]). Every call to a function with a tuple at the end of its body returns the result of evaluating each listed expression in order.

For example, the sumDiff() function below calculates both the sum and difference of the values passed to its val1 and val2 parameters. Its body consists of a two-item tuple containing the addition and subtraction [operations](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md):

```
//@function Returns a tuple containing the sum and difference between the `val1` and `val2` values, respectively.
sumDiff(float val1, float val2) =>
    [val1 + val2, val1 - val2]
```

Note that:
- The val1 and val2 parameters include the [float](https://www.tradingview.com/pine-script-reference/v6/#type_float) keyword in their declarations. Therefore, both parameters are of the type “float”, and they accept only “float” or “int” arguments. See the [Declaring parameter types](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) section for more information.

Because the end of the function’s body is a two-item tuple, each call to the function always returns two separate values. To assign the function’s results to variables, the script must use a [tuple declaration](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) containing one new variable for each returned item. It is not possible to reassign existing tuples or to use previously declared variables within them.

## Functions that return multiple results (cont. 1)

The following example calls sumDiff() to calculate the sum and difference between two pseudorandom values. The script uses a tuple declaration containing two variables, sum and diff, to store the values returned by the call. Then, it plots the values of those variables on the chart:

```
//@version=6
indicator("Functions that return multiple results demo")

//@function Returns a tuple containing the sum and difference between the `val1` and `val2` values, respectively.
sumDiff(float val1, float val2) =>
    [val1 + val2, val1 - val2]

// Call `sumDiff()` with two pseudorandom arguments, and use a tuple declaration with one variable for each separate result.
[sum, diff] = sumDiff(math.random(), math.random())

// Plot the `sum` and `diff` series.
plot(sum,  "Sum",        color.teal,   3)
plot(diff, "Difference", color.maroon, 3)
```

In some cases, a script might not require all the results from the tuple returned by a function call. Instead of writing unique identifiers for every variable in the tuple declaration, programmers can [use an underscore](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) as the identifier for each variable that the script does not require. All variables with the name _ are not usable in the script’s calculations.

For example, if we change sum to _ in the previous script’s tuple declaration, the first value returned by the sumDiff() call is inaccessible to the script. Attempting to use the identifier elsewhere in the code causes a compilation error, as shown by the first [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) call in the script version below:
