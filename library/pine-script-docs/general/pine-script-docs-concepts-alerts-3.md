---
title: "Alerts: ​alert()​ function events"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/alerts
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Alerts: ​alert()​ function events."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts-4.md
---

# Alerts

> Source: https://www.tradingview.com/pine-script-docs/concepts/alerts · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Alerts: ​alert()​ function events.

## ​alert()​ function events

The [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) function has the following signature:

```

alert(message, freq)
```

message

A “series string” representing the message text sent when the alert triggers. Because this argument allows “series” values, it can be generated at runtime and differ bar to bar, making it dynamic.

freq

An “input string” specifying the triggering frequency of the alert. Valid arguments are:
- alert.freq_once_per_bar: Only the first call per realtime bar triggers the alert (default value).
- alert.freq_once_per_bar_close: An alert is only triggered when the realtime bar closes and an [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) call is executed during that script iteration.
- alert.freq_all: All calls during the realtime bar trigger the alert.

The [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) function can be used in both indicators and strategies. For an [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) call to trigger a script alert configured on alert() function calls, the script's logic must allow the [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) call to execute, and the frequency determined by the freq parameter must allow the alert to trigger.

Note that by default, strategies are recalculated at the bar's close, so if the [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) function with the frequency alert.freq_all or alert.freq_once_per_bar is used in a strategy, then it will be called no more often than once at the bar's close. In order to enable the [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) function to be called during the bar construction process, you need to enable the calc_on_every_tick option.

#### Using all ​alert()​ calls

Let's look at an example where we detect crosses of the RSI centerline:

## ​alert()​ function events (cont. 1)

```
//@version=6
indicator("All `alert()` calls")
r = ta.rsi(close, 20)

// Detect crosses.
xUp = ta.crossover( r, 50)
xDn = ta.crossunder(r, 50)
// Trigger an alert on crosses.
if xUp
    alert("Go long (RSI is " + str.tostring(r, "#.00)"))
else if xDn
    alert("Go short (RSI is " + str.tostring(r, "#.00)"))

plotchar(xUp, "Go Long",  "▲", location.bottom, color.lime, size = size.tiny)
plotchar(xDn, "Go Short", "▼", location.top,    color.red,  size = size.tiny)
hline(50)
plot(r)
```

If a script alert is created from this script:
- When RSI crosses the centerline up, the script alert will trigger with the “Go long...” message. When RSI crosses the centerline down, the script alert will trigger with the “Go short...” message.
- Because no argument is specified for the freq parameter in the [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) call, the default value of alert.freq_once_per_bar will be used, so the alert will only trigger the first time each of the [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) calls is executed during the realtime bar.
- The message sent with the alert is composed of two parts: a constant string and then the result of the [str.tostring()](https://www.tradingview.com/pine-script-reference/v6/#fun_str%7Bdot%7Dtostring) call which will include the value of RSI at the moment where the [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) call is executed by the script. An alert message for a cross up would look like: “Go long (RSI is 53.41)”.
- Because a script alert always triggers on any occurrence of a call to [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert), as long as the frequency used in the call allows for it, this particular script does not allow a script user to restrict his script alert to longs only, for example.
