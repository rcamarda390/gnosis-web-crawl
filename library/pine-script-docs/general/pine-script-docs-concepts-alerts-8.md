---
title: "Alerts: ​alertcondition()​ events (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/alerts
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Alerts: ​alertcondition()​ events (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts-7.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts-9.md
---

# Alerts

> Source: https://www.tradingview.com/pine-script-docs/concepts/alerts · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Alerts: ​alertcondition()​ events (cont. 1).

## ​alertcondition()​ events (cont. 1)

A “const string” optional argument that specifies the text message to display when the alert triggers. The text will appear in the “Message” field of the “Create Alert” dialog box, from where script users can then modify it when creating an alert. As this argument must be a “const string”, it must be known at compilation time and thus cannot vary bar to bar. It can, however, contain placeholders which will be replaced at runtime by dynamic values that may change bar to bar. See this page's Placeholders section for a list.

The [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition) function does not include a freq parameter. The frequency of alertcondition() alerts is determined by users in the “Create Alert” dialog box.

## Using one condition

Here is an example of code creating alertcondition() events:

```
//@version=6
indicator("`alertcondition()` on single condition")
r = ta.rsi(close, 20)

xUp = ta.crossover( r, 50)
xDn = ta.crossunder(r, 50)

plot(r, "RSI")
hline(50)
plotchar(xUp, "Long",  "▲", location.bottom, color.lime, size = size.tiny)
plotchar(xDn, "Short", "▼", location.top,    color.red,  size = size.tiny)

alertcondition(xUp, "Long Alert",  "Go long")
alertcondition(xDn, "Short Alert", "Go short ")
```

Because we have two [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition) calls in our script, two different alerts will be available in the “Create Alert” dialog box's “Condition” field: “Long Alert” and “Short Alert”.

If we wanted to include the value of RSI when the cross occurs, we could not simply add its value to the message string using str.tostring(r), as we could in an [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) call or in an alert_message argument in a strategy. We can, however, include it using a placeholder. This shows two alternatives:

```
alertcondition(xUp, "Long Alert",  "Go long. RSI is {{plot_0}}")
alertcondition(xDn, "Short Alert", 'Go short. RSI is {{plot("RSI")}}')
```

Note that:
- The first line uses the {{plot_0}} placeholder, where the plot number corresponds to the order of the plot in the script.
- The second line uses the {{plot("[plot_title]")}} type of placeholder, which must include the title of the [plot](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) call used in our script to plot RSI. Double quotes are used to wrap the plot's title inside the {{plot("RSI")}} placeholder. This requires that we use single quotes to wrap the message string.
- Using one of these methods, we can include any numeric value that is plotted by our indicator, but as strings cannot be plotted, no string variable can be used.
