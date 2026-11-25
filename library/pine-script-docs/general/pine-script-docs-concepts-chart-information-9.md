---
title: "Chart information: Session information (cont. 6)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/chart-information
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Chart information: Session information (cont. 6)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-8.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-10.md
---

# Chart information

> Source: https://www.tradingview.com/pine-script-docs/concepts/chart-information · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Chart information: Session information (cont. 6).

## Session information (cont. 6)

```
//@version=6
indicator("`syminfo.session` and `session.*` demo", format = format.volume)

// Create inputs for highlighting the first or last bar in a given session type.
string firstLastInput  = input.string("First", "Highlight", ["First", "Last"], inline = "0")
string regularExtendInput = input.string(
    "Regular Session", "Bar In ", ["Regular Session", "Extended/Overnight Hours"], inline = "0"
)

// Raise an error if the current chart does not use an "Extended" or "24 hour" session.
if not (syminfo.session == session.extended or syminfo.session == "24h")
    runtime.error("Open an intraday chart with an 'Extended' or '24 hour' session to use this script.")

// Declare persistent variables to store the total volume for regular, pre-market, post-market, and overnight hours.
var float regularTotal    = 0.0
var float premarketTotal  = 0.0
var float postmarketTotal = 0.0
var float overnightTotal  = 0.0

// For each session, accumulate the current session's total and reset the previous session's total to 0.
if session.ismarket
    regularTotal += volume
    premarketTotal := 0.0
else if session.ispremarket
    premarketTotal += volume
    postmarketTotal := 0.0
    overnightTotal := 0.0
else if session.ispostmarket
    postmarketTotal += volume
    regularTotal := 0.0
else
    overnightTotal += volume
    postmarketTotal := 0.0

//@variable Is `true` for the first or last bar in the specified session type, and `false` for all others.
bool highlightBar = if firstLastInput == "First"
    regularExtendInput == "Regular Session" ? session.isfirstbar_regular : session.isfirstbar
else
    regularExtendInput == "Regular Session" ? session.islastbar_regular : session.islastbar

// Plot the total volume for each session.
plot(regularTotal    == 0 ? na : regularTotal,    "Regular total volume",     #ff623b, style = plot.style_areabr)
plot(premarketTotal  == 0 ? na : premarketTotal,  "Pre-market total volume",  #ff9800, style = plot.style_areabr)
plot(postmarketTotal == 0 ? na : postmarketTotal, "Post-market total volume", #2962ff, style = plot.style_areabr)
plot(overnightTotal  == 0 ? na : overnightTotal,  "Overnight total volume",   #d500f9, style = plot.style_areabr)

// Highlight the background of the specified first/last bar in gray.
bgcolor(highlightBar ? #787b8680 : na, title = "First/Last bar highlight")

```

## Session information (cont. 7)

Refer to the [Sessions](by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md) page to learn more about market sessions and the session-related built-ins.

## Symbol information

The built-in variables in the syminfo namespace hold essential information about the chart’s symbol and the underlying instrument. Most of these variables, excluding [syminfo.main_tickerid](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.main_tickerid), can also represent information relating to a requested dataset if a script uses them as the expression argument in a request.*() function call. Most syminfo.* variables have the “simple” [type qualifier](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), because their values do not change after the first bar. However, the variables relating to analyst recommendations and targets have the “series” qualifier, because they store dynamic data that can change over time.
