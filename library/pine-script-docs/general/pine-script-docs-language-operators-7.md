---
title: "Operators: Compound assignment operators (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/operators
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Operators: Compound assignment operators (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-operators.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-operators-6.md
---

# Operators

> Source: https://www.tradingview.com/pine-script-docs/language/operators · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Operators: Compound assignment operators (cont. 2).

## Compound assignment operators (cont. 2)

The += operator also acts as a [concatenation](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) operator when both operands are [strings](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md). For example, if a symTicker variable holds the string "NASDAQ:", then symTicker += "AAPL" appends the "AAPL" characters to the "NASDAQ:" characters to create a new “string” value "NASDAQ:AAPL", which is then assigned back to symTicker.

[

Previous

#### Variable declarations](/pine-script-docs/language/variable-declarations)[

Next

#### Conditional structures](/pine-script-docs/language/conditional-structures)

## On this page[

- Introduction](#introduction)[
- Arithmetic operators](#arithmetic-operators)[
- Comparison operators](#comparison-operators)[
- Logical operators](#logical-operators)[
- ?: ternary operator](#-ternary-operator)[
- [] history-referencing operator](#-history-referencing-operator)[
- Operator precedence](#operator-precedence)[
- = assignment operator](#-assignment-operator)[
- := reassignment operator](#-reassignment-operator)[
- Compound assignment operators](#compound-assignment-operators)
