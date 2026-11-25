---
title: "Inputs: Symbol input"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/inputs
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Inputs: Symbol input."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs-9.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs-11.md
---

# Inputs

> Source: https://www.tradingview.com/pine-script-docs/concepts/inputs · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Inputs: Symbol input.

## Symbol input

The [input.symbol()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.symbol) function creates an input widget that mirrors the chart’s “Symbol Search” widget. It returns a “string” ticker identifier representing the chosen symbol and exchange, which scripts can use in request.*() calls to retrieve data from other contexts.

The script below uses [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) to retrieve the value of a [ta.rsi()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.rsi) call evaluated on a user-specified symbol’s prices. It plots the requested result on the chart in a separate pane:

```
//@version=6
indicator("Symbol input demo", "RSI")

//@variable The ticker ID of the requested data. By default, it is an empty "string", which specifies the main symbol.
string symbolInput = input.symbol("", "Symbol")

//@variable The 14-bar RSI of `close` prices for the `symbolInput` symbol on the script's main timeframe.
float symbolRSI = request.security(symbolInput, timeframe.period, ta.rsi(close, 14))

// Plot the `symbolRSI` value.
plot(symbolRSI, "RSI", color.aqua)
```

Note that:
- The defval argument in the [input.symbol()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.symbol) call is an empty “string”. When the [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call in this example uses this default value as the symbol argument, it calculates the RSI using the chart symbol’s data. If the user wants to revert to the chart’s symbol after choosing another symbol, they can select “Reset settings” from the “Defaults” dropdown at the bottom of the “Settings” menu.

## Session input

Session inputs are useful to gather start-stop values for periods of time. The [input.session()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.session) built-in function creates an input widget allowing users to specify the beginning and end time of a session. Selections can be made using a dropdown menu, or by entering time values in “hh:mm” format.

The value returned by [input.session()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.session) is a valid string in session format. See the manual's page on [sessions](by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md) for more information.

Session information can also contain information on the days where the session is valid. We use an [input.string()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.string) function call here to input that day information:

```
//@version=6
indicator("Session input", "", true)
string sessionInput = input.session("0600-1700", "Session")
string daysInput = input.string("1234567", tooltip = "1 = Sunday, 7 = Saturday")
sessionString = sessionInput + ":" + daysInput
inSession = not na(time(timeframe.period, sessionString))
bgcolor(inSession ? color.silver : na)
```
