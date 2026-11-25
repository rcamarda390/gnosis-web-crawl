---
title: "Identifiers"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/identifiers
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Identifiers."
relates_to:
---

# Identifiers

> Source: https://www.tradingview.com/pine-script-docs/language/identifiers · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Identifiers.

Identifiers are names used for user-defined variables and functions:
- They must begin with an uppercase (A-Z) or lowercase (a-z) letter, or an underscore (_).
- The next characters can be letters, underscores or digits (0-9).
- They are case-sensitive.

Here are some examples:

```
myVar
_myVar
my123Var
functionName
MAX_LEN
max_len
maxLen
3barsDown  // NOT VALID!

```

The Pine Script® [Style Guide](by-subject/pine-script-docs/general/pine-script-docs-writing-style-guide.md) recommends using uppercase SNAKE_CASE for constants, and camelCase for other identifiers:

```
GREEN_COLOR = #4CAF50
MAX_LOOKBACK = 100
int fastLength = 7
// Returns 1 if the argument is `true`, 0 if it is `false` or `na`.
zeroOne(boolValue) => boolValue ? 1 : 0

```

 [

Previous

####   Script structure  ](/pine-script-docs/language/script-structure) [

Next

####  Declaration statements   ](/pine-script-docs/language/declaration-statements)
