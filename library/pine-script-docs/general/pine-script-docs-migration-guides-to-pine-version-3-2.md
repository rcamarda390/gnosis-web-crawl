---
title: "To Pine Script® version 3: Math operations with booleans are forbidden"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-3
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use To Pine Script® version 3: Math operations with booleans are forbidden."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-3.md
---

# To Pine Script® version 3

> Source: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-3 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use To Pine Script® version 3: Math operations with booleans are forbidden.

## Math operations with booleans are forbidden

In Pine Script v2 there were rules of implicit conversion of booleans into numeric types. In v3 this is forbidden. There is a conversion of numeric types into booleans instead (0 and na values are false, all the other numbers are true). Example (In v2 this code compiles fine):

```
//@version=2
study("My Script")
s = close >= open
s1 = close[1] >= open[1]
s2 = close[2] >= open[2]
sum = s + s1 + s2
col = sum == 1 ? white : sum == 2 ? blue : sum == 3 ? red : na
bgcolor(col)
```

Variables s, s1 and s2 are of bool type. But at line 6 we add three of them and store the result in a variable sum. sum is a number, since we cannot add booleans. Booleans were implicitly converted to numbers (true values to 1.0 and false to 0.0) and then they were added.

This approach leads to unintentional errors in more complicated scripts. That's why we no longer allow implicit conversion of booleans to numbers.

If you try to compile this example as a Pine Script v3 code, you'll get an error: Cannot call operator + with arguments (series__bool, series__bool); <...> It means that you cannot use the addition operator with boolean values. To make this example work in Pine Script v3 you can do the following:

```
//@version=3
study("My Script")
bton(b) =>
    b ? 1 : 0
s = close >= open
s1 = close[1] >= open[1]
s2 = close[2] >= open[2]
sum = bton(s) + bton(s1) + bton(s2)
col = sum == 1 ? white : sum == 2 ? blue : sum == 3 ? red : na
bgcolor(col)
```

Function bton (abbreviation of boolean-to-number) explicitly converts any boolean value to a number if you really need this.

[

Previous

#### To Pine Script® version 4](/pine-script-docs/migration-guides/to-pine-version-4)[

Next

#### To Pine Script® version 2](/pine-script-docs/migration-guides/to-pine-version-2)

## On this page[

- Overview](#to-pine-script-version-3)[
- Default behaviour of security function has changed](#default-behaviour-of-security-function-has-changed)[
- Self-referenced variables are removed](#self-referenced-variables-are-removed)[
- Forward-referenced variables are removed](#forward-referenced-variables-are-removed)[
- Resolving a problem with a mutable variable in a security expression](#resolving-a-problem-with-a-mutable-variable-in-a-security-expression)[
- Math operations with booleans are forbidden](#math-operations-with-booleans-are-forbidden)
