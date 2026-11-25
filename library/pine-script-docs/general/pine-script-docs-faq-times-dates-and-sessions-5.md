---
title: "Times, dates, and sessions: How can I track the highs and lows within a specific session or time of day?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/times-dates-and-sessions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Times, dates, and sessions: How can I track the highs and lows within a specific session or time of day?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-times-dates-and-sessions.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-times-dates-and-sessions-4.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-times-dates-and-sessions-6.md
---

# Times, dates, and sessions

> Source: https://www.tradingview.com/pine-script-docs/faq/times-dates-and-sessions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Times, dates, and sessions: How can I track the highs and lows within a specific session or time of day?.

## How can I track the highs and lows within a specific session or time of day?

To find if a time is within a specific session, pass a [time-based session string](by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md) to the [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) function, which retrieves the UNIX time of the current bar based on a given timeframe and session. If the time point falls outside the session, the function returns [na](https://www.tradingview.com/pine-script-reference/v6/#var_na).

In the following example script, on the first bar that the time is in session, we set the hi and lo variables to the source inputs provided by the user ([high](https://www.tradingview.com/pine-script-reference/v6/#var_high) and [low](https://www.tradingview.com/pine-script-reference/v6/#var_low) by default). During the session we trail the hi value up and the lo value down. The script also highlights the background red when a bar’s time falls outside the session time.

## How can I track the highs and lows within a specific session or time of day? (cont. 1)

```
//@version=6
indicator("Session high/low", overlay = true)

const string DEFAULT = "Default"
const string EQ1     = "On"
const string EQ2     = "Off"

// Inputs
bool   showHiInput      = input.string(EQ1,          "Show highs",            options = [EQ1, EQ2]) == EQ1
bool   showLoInput      = input.string(EQ1,          "Show lows",             options = [EQ1, EQ2]) == EQ1
float  srcHiInput       = input.source(high,         "Source for Highs")
float  srcLoInput       = input.source(low,          "Source for Lows")
string sessionInput     = input.session("1200-1500", "Allowed hours")
string timezoneInput    = input.string(DEFAULT,      "Time zone", options = [DEFAULT, "GMT-12", "GMT-11", "GMT-10",
  "GMT-9", "GMT-8", "GMT-7", "GMT-6", "GMT-5", "GMT-4", "GMT-3", "GMT-2",  "GMT-1",  "GMT-0",  "GMT+1",  "GMT+2",
  "GMT+3", "GMT+4", "GMT+5", "GMT+6", "GMT+7", "GMT+8", "GMT+9", "GMT+10", "GMT+11", "GMT+12", "GMT+13", "GMT+14"])

// Check to see if we are in allowed hours using session info.
int timeInSession = time(timeframe.period, sessionInput, timezoneInput == DEFAULT ? syminfo.timezone : timezoneInput)
bool timeIsAllowed = not na(timeInSession)
var float hi = na
var float lo = na
if timeIsAllowed
    // We are entering allowed hours; reset hi/lo.
    if not timeIsAllowed[1]
        hi := srcHiInput
        lo := srcLoInput
    else
        // We are in allowed hours; track hi/lo.
        hi := math.max(srcHiInput, hi)
        lo := math.min(srcLoInput, lo)

// Plot hi/lo within allowed hours.
plot(showHiInput and timeIsAllowed ? hi : na, "Highs", color.lime,    3, plot.style_circles)
plot(showLoInput and timeIsAllowed ? lo : na, "Lows",  color.fuchsia, 3, plot.style_circles)
bgcolor(not timeIsAllowed ? color.new(color.red, 90) : na)
```

## How can I track the highs and lows within a specific session or time of day? (cont. 2)

Note that:
- We use the 3-parameter version of the [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) function to ascertain whether we are within user-specified hours and time zone for tracking highs and lows.
- We pass a session input and an optional time zone to the [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) function.

## How can I make an entire custom session visible?

Scripts can use custom time-based sessions by defining a session string, as explained in the [Time-based sessions](by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md) section of the [Sessions](by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md) page.

The following example script takes a user-defined session and marks it on the chart using lines and a linefill. The script highlights the session that the current bar is in, or if the current bar is outside a session, it highlights the next future session:
