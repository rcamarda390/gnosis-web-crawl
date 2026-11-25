---
title: "Debugging: Extracting data from local scopes (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/debugging
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Debugging: Extracting data from local scopes (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-27.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-29.md
---

# Debugging

> Source: https://www.tradingview.com/pine-script-docs/writing/debugging · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Debugging: Extracting data from local scopes (cont. 4).

## Extracting data from local scopes (cont. 4)

Note that:
- We added a tuple at the end of the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure’s block to return the upperRange and lowerRange values from its local scope. The function assigns the result to a two-variable tuple in its main scope, enabling it to include the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure’s local values in the return expression.

#### Extraction using reference types

Reference types, including all [special types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) and [user-defined types (UDTs)](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), serve as structures for creating objects. Each object has an associated reference that distinguishes it and provides access to its data. Unlike fundamental types, variables of reference types do not store values directly. Instead, they hold the references for specific objects in memory.

An advanced, flexible way to extract data from local scopes is to initialize reference-type objects – such as instances of [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) or UDTs – in the global scope and store local variable data in their elements or fields.

## Extracting data from local scopes (cont. 5)

This technique is especially useful for extracting data from [user-defined functions](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) and [methods](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md). Although functions can access global variables, they cannot reassign them like global [conditional structures](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md) and [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) can. Consequently, they cannot update the data held by global variables of fundamental types. However, scripts do not modify reference types by reassigning their variables; they access objects via their references and use methods or field reassignments to update their data. As such, scripts can update global collections or UDT instances from inside function scopes.

For example, this modified version of our [initial script](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) declares a global debugData variable that holds the reference of a [map](https://www.tradingview.com/pine-script-reference/v6/#type_map) with “string” keys and “float” values. Each [map.put()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.put) call inside the customMA() scope modifies the map by adding a key-value pair containing a local variable’s name and value. After calling customMA(), the script uses [map.get()](https://www.tradingview.com/pine-script-reference/v6/#fun_map.get) calls on debugData to retrieve the stored information for its debugging outputs:
