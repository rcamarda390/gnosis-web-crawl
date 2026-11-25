---
title: "Variable declarations: Tuple declarations (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/variable-declarations
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Variable declarations: Tuple declarations (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations-8.md
---

# Variable declarations

> Source: https://www.tradingview.com/pine-script-docs/language/variable-declarations · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Variable declarations: Tuple declarations (cont. 2).

## Tuple declarations (cont. 2)

For example, the code block below defines a calcWidthAndColor() function that returns a two-item tuple. The tuple contains a “float” value representing the width between two bands, and a “color” value based on the width value. The code then calls that function using variables from the previous example declaration as arguments, and uses a tuple declaration to declare two new variables to store the returned values:

```
//@function Calculates the width between two bands, and a gradient color based on the normalized width over a
//          specified length.
calcWidthAndGradient(float upper, float lower, int length, color upperColor, color lowerColor) =>
    float width = upper - lower
    float normWidth = width / ta.highest(width, length)
    color gradient = color.from_gradient(normWidth, 0, 1, lowerColor, upperColor)
    // Return a tuple containing the values of `width` ("series float") and `gradient` ("series color").
    [width, gradient]

[bbMiddle, bbUpper, bbLower] = ta.bb(close, 5, 4)

// Declares two variables named `bandWidth` and `widthColor` to store the values returned by `calcWidthAndGradient()`.
// `bandWidth` stores the returned `width` value, and `widthColor` stores the returned `gradient` value.
[bandWidth, widthColor] = calcWidthAndGradient(bbUpper, bbLower, 5, color.orange, color.purple)
```

Note that:
- The upper, lower, length, upperColor, and lowerColor identifiers in the function definition represent parameters, which determine the types of arguments that a call to the function requires.
- The function definition uses [single-variable declarations](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) in its body to create variables that store the necessary data for the function’s calculations. Those variables are available only inside the function definition; a script cannot access them in any other [scope](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md).

## Tuple declarations (cont. 3)

Programmers often use tuple declarations to declare multiple variables that store results returned by [conditional structures](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md). Similar to a function, a conditional structure returns a tuple if the final code in each local block is a tuple of expressions.

For example, the following code block declares two variables, lowColor and highColor, to hold “color” values returned by a [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch) structure based on the value of a [string input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md):

```
//@variable Holds a string to specify a colorful or grayscale style.
string styleInput = input.string("Color", "Style", ["Color", "Grayscale"])

// Declares two variables named `lowColor` and `highColor` to hold the two values returned by the `switch` structure.
// The value of `lowColor` is `color.purple` or `#606060`, and the value of `highColor` is `color.orange` or `#b1b1b1`.
[lowColor, highColor] = switch styleInput
    "Color" => [color.purple, color.orange]
    =>         [#606060, #b1b1b1]
```

The following script combines all three examples above to calculate a set of Bollinger Bands, their width, and a gradient color, then plots all the values on the chart:
