---
title: "pine-script-docs errors--CW10003: Exceptions"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/CW10003
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use pine-script-docs errors--CW10003: Exceptions."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-cw10003.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-cw10003-4.md
---

# pine-script-docs errors--CW10003

> Source: https://www.tradingview.com/pine-script-docs/errors/CW10003 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--CW10003: Exceptions.

## Exceptions

Not all functions use previous values from their scopes in their calculations. Calls to such functions do not require execution on every bar for correct results. For example, the built-in [math.max()](https://www.tradingview.com/pine-script-reference/v6/#fun_math.max) function returns the maximum value from its specified arguments. It does not use past values from its scope in its calculations. Therefore, calling the function conditionally or iteratively does not affect the function’s behavior.

If the use of a function call in a local block does not cause a compiler warning, it is typically safe to use the call in that block without affecting the call’s calculations. However, if the warning occurs, move the function call to the global scope and outside [ternary](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) or [and](https://www.tradingview.com/pine-script-reference/v6/#kw_and)/[or](https://www.tradingview.com/pine-script-reference/v6/#kw_or) operations to ensure consistency. If you choose to keep a function call within a local block or a conditional expression despite encountering a warning, [debug](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) the script carefully to avoid unintended results.

[

Previous

#### CE10117](/pine-script-docs/errors/CE10117)[

Next

#### CW10026](/pine-script-docs/errors/CW10026)

## On this page[

- The function “X” should be called on each calculation for consistency. It is recommended to extract the call from this scope.](#the-function-x-should-be-called-on-each-calculation-for-consistency-it-is-recommended-to-extract-the-call-from-this-scope)[
- Why this behavior?](#why-this-behavior)[
- Exceptions](#exceptions)
