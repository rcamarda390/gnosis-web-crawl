---
title: "Loops: Structure and syntax"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/loops
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Loops: Structure and syntax."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-5.md
---

# Loops

> Source: https://www.tradingview.com/pine-script-docs/language/loops · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Loops: Structure and syntax.

## Structure and syntax

In any loop statement, programmers define the criteria under which a script remains in a loop and performs iterations, where an iteration refers to one execution of the code within the loop’s [local block](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) (body). These criteria are part of the loop header. A script evaluates the header’s criteria before each iteration, only allowing new iterations to occur while they remain valid. When the header’s criteria are no longer valid, the script exits the loop and skips over its body.

The specific header syntax varies with each loop statement ([for](https://www.tradingview.com/pine-script-reference/v6/#kw_for), [while](https://www.tradingview.com/pine-script-reference/v6/#kw_while), or [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in)) because each uses distinct criteria to control its iterations. Effective use of loops entails choosing the structure with control criteria best suited for a script’s required tasks. See the [for loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md), [while loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md), and [for…in loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) sections below for more information on each loop statement and its control criteria.

All loop statements in Pine Script follow the same general syntax:

```

[variables = | :=] loop_header

    statements | continue | break

    return_expression
```

## Structure and syntax (cont. 1)

Where:
- loop_header represents the loop structure’s header statement, which defines the criteria that control the loop’s iterations.
- statements represents the code statements and expressions within the loop’s body, i.e., the indented block of code beneath the loop header. All code within the body belongs to the loop’s [local scope](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md).
- continue and break are loop-specific keywords that control the flow of a loop’s iterations. The continue keyword instructs the script to skip the remainder of the current loop iteration and continue to the next iteration. The break keyword prompts the script to stop the current iteration and exit the loop entirely. See [this section](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) below for more information.
- return_expression refers to the last code line or block within the loop’s body. The loop returns the results from this code after the final iteration. If the loop skips parts of some iterations or stops prematurely due to a continue or break statement, the returned values or references are those of the latest iteration that evaluated this code. To use the loop’s returned results, assign them to a variable or [tuple](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).
- variables represents an optional variable or tuple to hold the values or references from the last evaluation of the return_expression. The script can assign the loop’s returned results to variables only if the results are not [void](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). If the loop’s conditions prevent iteration, or if no iterations evaluate the return_expression, the variables’ assigned values and references are [na](https://www.tradingview.com/pine-script-reference/v6/#var_na).

Note
