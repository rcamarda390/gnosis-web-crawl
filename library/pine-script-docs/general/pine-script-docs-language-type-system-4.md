---
title: "Type system: const (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: const (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-5.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: const (cont. 3).

## const (cont. 3)

Programmers can restrict the behavior of a variable and force constant assignments on each execution by prefixing its declaration with the [const](https://www.tradingview.com/pine-script-reference/v6/#type_const) keyword, followed by a [type keyword](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) or type identifier. If a variable includes [const](https://www.tradingview.com/pine-script-reference/v6/#type_const) in its declaration, the script cannot change its value with the reassignment or compound assignment [operators](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md). This restriction applies even if the new assigned value is still a constant.

For example, the script below declares a myVar variable using the [const](https://www.tradingview.com/pine-script-reference/v6/#type_const) keyword. Then, it attempts to change the variable’s value with the [+=](https://www.tradingview.com/pine-script-reference/v6/#op_+=) operator, causing a compilation error:

```
//@version=6
indicator("Cannot reassign `const` variable demo")

//@variable A "float" variable declared using the `const` keyword.
const float myVar = 0.0

// Using the `+=` operator on `myVar` causes an error, because scripts *cannot* modify variables declared using `const`.
myVar += 1.0

plot(myVar)
```

For a variable of any [value type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), applying the [const](https://www.tradingview.com/pine-script-reference/v6/#type_const) keyword to the declaration prevents the script from assigning a value qualified as “input”, “simple”, or “series”. Likewise, if a [user-defined function](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) parameter of these types includes the keyword in its declaration, it accepts only “const” values.

## const (cont. 4)

NoteUsing the [const](https://www.tradingview.com/pine-script-reference/v6/#type_const) keyword in a script is usually optional. However, the keyword is required when defining exported variables in [libraries](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md).

The following script attempts to use the value of the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) variable as the initial value of a myVar variable declared using the [const](https://www.tradingview.com/pine-script-reference/v6/#type_const) keyword. However, [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) is not compatible with the variable, so a compilation error occurs. The value of [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) is of the type “series float”, because it updates from bar to bar, but the myVar variable requires a “const float” value:

```
//@version=6
indicator("Cannot assign values with stronger qualifiers demo")

// This declaration causes an error. The value of `close` is of the type "series float",
// but `myVar` accepts only a "const float" value.
const float myVar = close

plot(myVar)
```

Note that:
- If we remove the [const](https://www.tradingview.com/pine-script-reference/v6/#type_const) keyword from the variable declaration, the myVar variable automatically inherits the “series” qualifier, and no error occurs.

## const (cont. 5)

NoteScripts can also use the [const](https://www.tradingview.com/pine-script-reference/v6/#type_const) keyword when declaring variables of most [special types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), such as [line](https://www.tradingview.com/pine-script-reference/v6/#type_line), [label](https://www.tradingview.com/pine-script-reference/v6/#type_label), and [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) types. However, this keyword does not set the qualifier of these variables; it only prevents the script from changing the variable’s assigned reference (ID) during each execution. Special types and other reference types always inherit the “series” qualifier. See the [Value vs. reference types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) section for advanced details.
