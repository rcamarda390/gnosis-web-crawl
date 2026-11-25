---
title: "Other timeframes and data: Requestable data (cont. 7)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: Requestable data (cont. 7)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-22.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-24.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: Requestable data (cont. 7).

## Requestable data (cont. 7)

```
//@version=6
indicator("Modifying variables after requests demo")

//@variable A counter that starts at 0 and increments by 1 on each bar.
var int counter = 0

//@variable Holds a consistent value of 0.
//          `request.security()` cannot evaluate `counter += 1` in its requested context
//          because that modification occurs *after* the call.
int requestedCounter = request.security(syminfo.tickerid, timeframe.period, counter)

// Increment the `counter` by 1. This operation is *not* included in the `requestedCounter` calculation.
counter += 1

// Plot both variables for comparison.
plot(counter, "Original counter", color.purple, 3)
plot(requestedCounter, "Requested counter", color.red, 3)

// Log the values of both variables in the Pine Logs pane.
if barstate.isconfirmed
    log.info("counter: {0}, requestedCounter: {1}", counter, requestedCounter)
```

#### Tuples

[Tuples](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) in Pine Script are comma-separated lists of expressions enclosed in square brackets. Programmers often use tuples when creating [functions](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md), [conditional structures](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md), or [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) that return multiple values or references from their local scopes.

The [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) function can accept a tuple as its expression argument, allowing scripts to request multiple series of different types using a single function call. The expressions within requested tuples can be of any type outlined throughout the [Requestable data](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) section of this page, excluding other tuples.

## Requestable data (cont. 8)

NoteThe combined size of all tuples returned by request.*() calls in a script cannot exceed 127 elements. See the [Tuple element limit](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md) section of the [Limitations](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md) page for more information.

Tuples are particularly helpful when a script needs to retrieve more than one value from a specific context.

For example, the following script calculates the percent rank of the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) series over length bars and assigns the result to the rank variable. It then calls [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) to request a tuple containing the values of rank, ta.crossover(rank, 50), and ta.crossunder(rank, 50) from a specified timeframe. The script plots the requestedRank series in a separate pane, then uses the result of a ternary expression based on the crossOver and crossUnder values within a [bgcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_bgcolor) call to conditionally highlight the pane’s background:

## Requestable data (cont. 9)

```
//@version=6
indicator("Requesting tuples demo", "Percent rank cross")

//@variable The timeframe of the request.
string timeframe = input.timeframe("240", "Timeframe")
//@variable The number of bars in the calculation.
int length = input.int(20, "Length")

//@variable The previous bar's percent rank of the `close` price over `length` bars.
float rank = ta.percentrank(close, length)[1]

// Request the `rank` value from another `timeframe`, and two "bool" values indicating the `rank` from the `timeframe`
// crossed over or under 50.
[requestedRank, crossOver, crossUnder] = request.security(
     syminfo.tickerid, timeframe, [rank, ta.crossover(rank, 50), ta.crossunder(rank, 50)],
     lookahead = barmerge.lookahead_on
 )

// Plot the `requestedRank` and create a horizontal line at 50.
plot(requestedRank, "Percent Rank", linewidth = 3)
hline(50, "Cross line", linewidth = 2)
// Highlight the background of all bars where the `timeframe`'s `crossOver` or `crossUnder` value is `true`.
bgcolor(crossOver ? color.new(color.green, 50) : crossUnder ? color.new(color.red, 50) : na)
```
