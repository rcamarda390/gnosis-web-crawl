---
title: "To Pine Script® version 6: Dynamic requests (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use To Pine Script® version 6: Dynamic requests (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-6-4.md
---

# To Pine Script® version 6

> Source: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-6 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use To Pine Script® version 6: Dynamic requests (cont. 2).

## Dynamic requests (cont. 2)

```
//@version=6
indicator("Dynamic `request` demo")
//For v5: must add `dynamic_requests = true` to `indicator()` for this code to work.

//@variable User-input toggle to display each symbol's `close` price on chart alongside average `close`.
bool showSymbols = input.bool(false, "Plot symbol closes")

//@variable Persistent array of "string" symbol ticker IDs to request for our custom index.
var array<string> symbols = array.from("NASDAQ:MSFT", "NASDAQ:AAPL", "NASDAQ:GOOGL", "NASDAQ:NVDA")

//@variable Array storing the `close` prices for the `symbols` on each bar.
array<float> symCloses = array.new<float>()

// Loop through `symbols` and request daily `close` prices.
for [i, sym] in symbols
    float reqClose = request.security(sym, "1D", close)
    symCloses.push(reqClose)

// Calculate and plot the average `close` for the `symbols` to create our custom index plot.
float avgClose = symCloses.avg()
plot(avgClose, "Avg close", avgClose >= avgClose[1] ? color.green : color.red, 3)

// Plot each symbol's `close` for reference if `showSymbols` is `true`.
plot(showSymbols ? symCloses.get(0) : na, "MSFT", color.blue)
plot(showSymbols ? symCloses.get(1) : na, "AAPL", color.navy)
plot(showSymbols ? symCloses.get(2) : na, "GOOGL", color.aqua)
plot(showSymbols ? symCloses.get(3) : na, "NVDA", color.teal)
```

There are minor differences between dynamic and non-dynamic requests in some obscure cases, such as when using the result of one [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call in the expression argument of another call. As a result, a valid v5 script without dynamic requests can behave differently after conversion to v6, even if nothing related to the requests was changed in the code.

## Dynamic requests (cont. 3)

Fix: In Pine v6, the dynamic_requests parameter of the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator), [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy), and [library()](https://www.tradingview.com/pine-script-reference/v6/#fun_library) functions is true by default. If you find differences in a request.*() call’s behavior after converting a script to v6, you can include dynamic_requests = false in the declaration statement to force dynamic requests off and replicate most of the previous v5 behavior.

It’s important to note that, in Pine v5, it is possible to call user-defined functions or methods containing request.*() calls inside the local blocks of loops and conditional structures without enabling dynamic requests. However, such calls still require “simple” arguments for all parameters defining the requested context, which limits their utility.

In Pine v6, calling a request.*() function from the scope of a loop or conditional structure is not allowed if dynamic_requests is set to false in the script’s declaration statement, even if the call is within a user-defined function. A v6 script that attempts to use wrapped request.*() calls in local scopes without dynamic requests enabled causes a compilation error.

Fix: If a v5 script specifies dynamic_requests is false in its declaration statement and uses functions containing request.*() calls inside local blocks, remove the explicit dynamic_requests argument when converting the script to v6. The converted script will use [dynamic requests](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) automatically, allowing the functions containing request.*() calls to work correctly inside local scopes.

## Types

The following changes have been made to how Pine handles types.
