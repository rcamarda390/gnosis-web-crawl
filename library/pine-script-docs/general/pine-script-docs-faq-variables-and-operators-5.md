---
title: "Variables and operators: Why do some logical expressions not evaluate as expected when ​na​ values are involved? (cont. "
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/variables-and-operators
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Variables and operators: Why do some logical expressions not evaluate as expected when ​na​ values are involved? (cont. ."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-variables-and-operators.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-variables-and-operators-4.md
---

# Variables and operators

> Source: https://www.tradingview.com/pine-script-docs/faq/variables-and-operators · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Variables and operators: Why do some logical expressions not evaluate as expected when ​na​ values are involved? (cont. .

## Why do some logical expressions not evaluate as expected when ​na​ values are involved? (cont. 1)

To avoid unwanted false negatives, write code that checks for [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values and, if necessary, replaces them. For a discussion of [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values and how to manage them, see the [​na​ value](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) section of the User Manual.

[

Previous

#### Times, dates, and sessions](/pine-script-docs/faq/times-dates-and-sessions)[

Next

#### Visuals](/pine-script-docs/faq/visuals)

## On this page[

- What is the variable name for the current price?](#what-is-the-variable-name-for-the-current-price)[
- Why declare variables with the var keyword?](#why-declare-variables-with-the-var-keyword)[
- What is varip used for?](#what-is-varip-used-for)[
- What’s the difference between ==, =, and :=?](#whats-the-difference-between---and-)[
- Can I use the := operator to assign values to past values of a series?](#can-i-use-the--operator-to-assign-values-to-past-values-of-a-series)[
- Why do the OHLC built-ins sometimes return different values than the ones shown on the chart?](#why-do-the-ohlc-built-ins-sometimes-return-different-values-than-the-ones-shown-on-the-chart)[
- Why do some logical expressions not evaluate as expected when na values are involved?](#why-do-some-logical-expressions-not-evaluate-as-expected-when-na-values-are-involved)
