---
title: "Type system: simple"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: simple."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-8.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: simple.

## simple

Values qualified as “simple” are established at runtime, while the script executes on the first available bar. Similar to values qualified as “input” or “const”, “simple” values do not change across bars.

All variables and function parameters that have the “simple” qualifier can accept only “simple”, “input”, or “const” values; they do not allow values qualified as “series”.

Many [built-in variables](by-subject/pine-script-docs/general/pine-script-docs-language-built-ins.md), such as most syminfo.* and timeframe.* variables, hold “simple” values instead of “const” or “input” because they depend on information that a script can obtain only after it starts running on a dataset. Likewise, various [built-in function](by-subject/pine-script-docs/general/pine-script-docs-language-built-ins.md) parameters require values with the “simple” qualifier or a weaker one.

The following script uses [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) with a calc_bars_count argument to retrieve a limited history of daily [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) values. It determines the number of historical days in the request based on the “simple string” value of [syminfo.type](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.type). For cryptocurrency symbols, the call requests 14 days of historical data. For other symbols, it requests 10 days of data. The script compiles successfully because the reqDays variable holds the type “simple int”, which matches the expected type for the calc_bars_count parameter:

## simple (cont. 1)

```
//@version=6
indicator("'simple' values demo")

//@variable The number of historical days in the data request. This variable's type is "simple int",
//          because the strongest qualified type in the calculation is "simple string".
reqDays = syminfo.type == "crypto" ? 14 : 10

//@variable The `close` value from the "1D" timeframe.
//          This call works because `calc_bars_count` expects a "simple int" argument.
requestedClose = request.security(syminfo.tickerid, "1D", close, calc_bars_count = reqDays)

plot(requestedClose)
```

Programmers can explicitly define variables and parameters that require “simple” values, or values with a weaker qualifier, by prefixing their declaration with the [simple](https://www.tradingview.com/pine-script-reference/v6/#type_simple) keyword, followed by a [type keyword](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). Variables declared with this keyword can hold runtime-calculated values that do not change across bars. These variables cannot accept values qualified as “series”, even if those values remain consistent on every bar.

The script below attempts to assign the result of a [math.random()](https://www.tradingview.com/pine-script-reference/v6/#fun_math.random) call to a rand variable declared with the [simple](https://www.tradingview.com/pine-script-reference/v6/#type_simple) keyword, causing a compilation error. The [math.random()](https://www.tradingview.com/pine-script-reference/v6/#fun_math.random) function returns a different value on each call, meaning its return type is “series float”. However, the [simple](https://www.tradingview.com/pine-script-reference/v6/#type_simple) keyword forces the rand variable to require a “simple float”, “input float”, or “const float” value:

## simple (cont. 2)

```
//@version=6
indicator("Cannot assign a 'series' value demo")

// This declaration causes an error. `math.random()` returns a "series float" value, but the `rand` variable
// requires a "float" value with the "simple" qualifier or a weaker one.
simple float rand = math.random()

plot(rand)
```

NoteUsing the [simple](https://www.tradingview.com/pine-script-reference/v6/#type_simple) keyword is optional in most cases. However, the keyword is required to define exported library functions that accept only arguments with “simple” or weaker qualifiers and return “simple” results. See the [Libraries](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md) page to learn more.
