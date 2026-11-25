---
title: "Strings: Checking for substrings (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strings
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strings: Checking for substrings (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-24.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strings-26.md
---

# Strings

> Source: https://www.tradingview.com/pine-script-docs/concepts/strings · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strings: Checking for substrings (cont. 1).

## Checking for substrings (cont. 1)

The following script creates a [spread symbol](https://www.tradingview.com/support/solutions/43000502298-spread-charts/) string from two [symbol inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) and requests price information from that spread symbol using a [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call. Before executing the request, the script calls [str.startswith()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.startswith) to check whether the spreadInput value starts with a leading space and forward slash (/), indicating that the first input is empty. If the call returns true, the script [replaces](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) the missing symbol in the “string” value with the chart’s symbol to prevent errors.

The script then plots the retrieved data as candles in a separate pane. The colors of the candles change if the chart is in [Bar Replay](https://www.tradingview.com/support/folders/43000547807-bar-replay/) mode. The script tests for Bar Replay mode by searching for the replay substring in the chart’s ticker identifier ([syminfo.tickerid](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.tickerid)) using a [str.contains()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.contains) call:

## Checking for substrings (cont. 2)

```
//@version=6
indicator("Checking for substrings demo")

//@variable A spread symbol created from two symbol inputs. The first input is an empty string by default.
var string spreadInput = input.symbol("", "Symbol 1") + " / " + input.symbol("BATS:SPY", "Symbol 2")

//@variable Is `true` if the `spreadInput` starts with ` /`, meaning the first input is empty.
var bool missingNumerator = str.startswith(spreadInput, " /")
//@variable A copy of the spreadInput` that inserts the chart's standard ticker ID when `missingNumerator` is `true`.
var string spread = missingNumerator ? str.replace(spreadInput, " /", ticker.standard() + " /") : spreadInput

// Request a tuple of OHLC data from the `spread` context.
[o, h, l, c] = request.security(" " + spread, "", [open, high, low, close])

//@variable Is `true` if the chart's ticker ID contains `replay`, meaning Bar Replay mode is active.
var bool isReplay = str.contains(syminfo.tickerid, "replay")

// Define variables to hold colors for up and down candles. Their values depend on whether `isReplay` is `true`.
var color upColor = isReplay ? color.blue : color.teal
var color dnColor = isReplay ? color.maroon : color.red

// Plot the candles in a separate pane.
plotcandle(o, h, l, c, "Spread candles", c > o ? upColor : dnColor)

// Log the original `spreadInput`, the final `spread` value, and the `isReplay` value` in the Pine Logs pane.
if barstate.isfirst
    log.info("\n\nOriginal input: {0}\nFinal spread: {1}\nReplay chart: {2}", spreadInput, spread, isReplay)
```

## Checking for substrings (cont. 3)

Note that:
- We used " /" as the substring value in the [str.startswith()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.startswith) call because an empty string does not detect the empty input value. When the substring specified in a [str.contains()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.contains), [str.startswith()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.startswith), or [str.endswith()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.endswith) call is empty, the function always returns true because the argument can match any position in a string’s sequence.
