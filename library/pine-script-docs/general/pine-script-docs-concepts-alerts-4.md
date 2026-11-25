---
title: "Alerts: ​alert()​ function events (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/alerts
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Alerts: ​alert()​ function events (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts-5.md
---

# Alerts

> Source: https://www.tradingview.com/pine-script-docs/concepts/alerts · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Alerts: ​alert()​ function events (cont. 2).

## ​alert()​ function events (cont. 2)

Note that:
- Contrary to an [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition) call which is always placed at column 0 (in the script's global scope), the [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) call is placed in the local scope of an [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) branch so it only executes when our triggering condition is met. If an [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) call was placed in the script's global scope at column 0, it would execute on all bars, which would likely not be the desired behavior.
- An [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition) could not accept the same string we use for our alert's message because of its use of the [str.tostring()](https://www.tradingview.com/pine-script-reference/v6/#fun_str%7Bdot%7Dtostring) call. [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition) messages must be constant strings.

Lastly, because [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) messages can be constructed dynamically at runtime, we could have used the following code to generate our alert events:

```
// Trigger an alert on crosses.
if xUp or xDn
    firstPart = (xUp ? "Go long" : "Go short") + " (RSI is "
    alert(firstPart + str.tostring(r, "#.00)"))
```

#### Using selective ​alert()​ calls

## ​alert()​ function events (cont. 3)

When users create a script alert on alert() function calls, the alert will trigger on any call the script makes to the [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) function, provided its frequency constraints are met. If you want to allow your script's users to select which [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) function call in your script will trigger a script alert, you will need to provide them with the means to indicate their preference in your script's inputs, and code the appropriate logic in your script. This way, script users will be able to create multiple script alerts from a single script, each behaving differently as per the choices made in the script's inputs prior to creating the alert in the charts UI.

Suppose, for our next example, that we want to provide the option of triggering alerts on only longs, only shorts, or both. You could code your script like this:

```
//@version=6
indicator("Selective `alert()` calls")
detectLongsInput  = input.bool(true,  "Detect Longs")
detectShortsInput = input.bool(true,  "Detect Shorts")
repaintInput      = input.bool(false, "Allow Repainting")

r = ta.rsi(close, 20)
// Detect crosses.
xUp = ta.crossover( r, 50)
xDn = ta.crossunder(r, 50)
// Only generate entries when the trade's direction is allowed in inputs.
enterLong  = detectLongsInput  and xUp and (repaintInput or barstate.isconfirmed)
enterShort = detectShortsInput and xDn and (repaintInput or barstate.isconfirmed)
// Trigger the alerts only when the compound condition is met.
if enterLong
    alert("Go long (RSI is " + str.tostring(r, "#.00)"))
else if enterShort
    alert("Go short (RSI is " + str.tostring(r, "#.00)"))

plotchar(enterLong,  "Go Long",  "▲", location.bottom, color.lime, size = size.tiny)
plotchar(enterShort, "Go Short", "▼", location.top,    color.red,  size = size.tiny)
hline(50)
plot(r)
```
