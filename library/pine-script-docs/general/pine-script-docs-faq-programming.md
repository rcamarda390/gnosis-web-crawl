---
title: "Programming"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/programming
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Programming."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-programming-2.md
---

# Programming

> Source: https://www.tradingview.com/pine-script-docs/faq/programming · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Programming.

## What does “scope” mean?

The scope of a variable is the part of a script that defines the variable and in which it can be referenced. There are two main types of scope: global and local.

 Global Scope: The global scope is all of the script that is not inside a [function](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md), [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) statement, or other [conditional structure](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md). Code from anywhere in the script can access global variables. There is only one global scope.

 Local Scope: Code that is inside a function or in any local block (one that is inset by four spaces) defines a local scope. Only code that is in the same local scope can access a local variable. There can be many local scopes.

The following example script gives an “Undeclared identifier” error when we try to access a local variable from the global scope.

```
//@version=6
indicator("Scope demo")

// Global scope
int globalValue = close > open ? 1 : -1

if barstate.isconfirmed
    // Local scope
    int localValue = close > open ? 1 : -1

plot(localValue, "Local variable", chart.fg_color, 2)
```

To fix this error, we can declare the variable in the global scope, thus making it accessible from any scope in the script, and then conditionally modify it within a local block:

```
//@version=6
indicator("Scope demo")

// Global scope
int globalValue = close > open ? 1 : -1
int localValue  = na

if barstate.isconfirmed
    // Local scope
    localValue := close > open ? 1 : -1

plot(localValue, "Local variable", chart.fg_color, 2)
```

## What does “scope” mean? (cont. 1)

Similarly, the following script gives an “Undeclared identifier” error when we try to access a variable defined in one local scope from another local scope. In this case, local scope 1 contains local scope 2, but the same problem would be present if they were on the same level. When a scope contains another one, the inner scope can access variables declared in the outer one, but not vice versa.

```
//@version=6
indicator("Scope demo")

bool isUpCandleWithLargerUpWick = false

if barstate.isconfirmed
    // Local scope 1
    bool upWickIsLarger = (high - math.max(open, close)) > (math.min(open,close) - low)
    if close > open
        // Local scope 2
        bool isUpCandle = true
    isUpCandleWithLargerUpWick := upWickIsLarger and isUpCandle ? true : false

plot(isUpCandleWithLargerUpWick, "Global variable depending on two local variables", chart.fg_color, 2)
```

For more information about scopes, see the [Code](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md) section of the User Manual.

## How can I convert a script to a newer version of Pine Script®?

See the [Migration Guides](by-subject/pine-script-docs/general/pine-script-docs-migration-guides-overview.md) section of the User Manual for instructions about upgrading the version of Pine that a script uses.

## Can I access the source code of “invite-only” or “closed-source” scripts?

No; only open scripts have their source code visible. The source code of protected and invite-only scripts is hidden and can only be seen by the script author.

Refer to the [Visibility types](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) section of the [Publishing scripts](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) page to learn more about the differences between open-source, protected, and invite-only scripts. To learn about the difference between public and private scripts, see the [Privacy types](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) section on that page.
