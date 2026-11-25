---
title: "Conditional structures: ​if​ used to return a value (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/conditional-structures
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Conditional structures: ​if​ used to return a value (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures-5.md
---

# Conditional structures

> Source: https://www.tradingview.com/pine-script-docs/language/conditional-structures · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Conditional structures: ​if​ used to return a value (cont. 1).

## ​if​ used to return a value (cont. 1)

This is an example showing how [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) is returned when no local block is executed. If close > open is false in here, [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) is returned:

```
x = if close > open
    close
```

Scripts can contain if structures with nested if and other conditional structures. For example:

```
if condition1
    if condition2
        if condition3
            expression
```

However, nesting these structures is not recommended from a performance perspective. When possible, it is typically more optimal to compose a single if statement with multiple logical operators rather than several nested if blocks:

```
if condition1 and condition2 and condition3
    expression
```

## ​switch​ structure

The [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch) structure exists in two forms. One switches on the different values of a key expression:

```

[[<declaration_mode>] [<type>] <identifier> = ]switch <expression>

    {<expression> => <local_block>}

    => <local_block>
```

The other form does not use an expression as a key; it switches on the evaluation of different expressions:

```

[[<declaration_mode>] [<type>] <identifier> = ]switch

    {<expression> => <local_block>}

    => <local_block>
```

where:
- Parts enclosed in square brackets ([]) can appear zero or one time, and those enclosed in curly braces ({}) can appear zero or more times.
- <declaration_mode> is the variable's [declaration mode](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md)
- <type> is optional, as in almost all Pine Script variable declarations (see [types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md))
- <identifier> is the variable's [name](by-subject/pine-script-docs/general/pine-script-docs-language-identifiers.md)
- <expression> can be a literal, a variable, an expression or a function call.
- <local_block> consists of zero or more statements followed by a return value, which can be a tuple of values. It must be indented by four spaces or a tab.
- The value assigned to the variable is the return value of the <local_block>, or [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) if no local block is executed.
- The => <local_block> at the end allows you to specify a return value which acts as a default to be used when no other case in the structure is executed.

Only one local block of a [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch) structure is executed. It is thus a structured switch that doesn't fall through cases. Consequently, break statements are unnecessary.

Both forms are allowed as the value used to initialize a variable.

## ​switch​ structure (cont. 1)

As with the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure, if no local block is executed, the expression returns either [false](https://www.tradingview.com/pine-script-reference/v6/#const_false) (when other local blocks return a “bool” value) or [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) (in all other cases).
