---
title: "Alerts: Limitations"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/alerts
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Alerts: Limitations."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-alerts.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-alerts-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-alerts-4.md
---

# Alerts

> Source: https://www.tradingview.com/pine-script-docs/faq/alerts · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Alerts: Limitations.

## Limitations

The [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition) function has some limitations:
- Each active alert condition counts toward the total number of alerts the user’s [plan](https://www.tradingview.com/pricing/) allows.
- Every [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition) call contributes to the script’s [plot count](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md).
- Only indicators can issue alert triggers with this function. Other script types do not raise a compilation error when they include calls to this function in their code, but each call has no effect.

By contrast, all calls to the [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) function count as one alert, regardless of the number of calls in the code. In addition, [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) calls do not contribute to a script’s plot count.

Similarly, if a user creates a strategy alert based on [order fill events](by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md), it counts as one alert, even though it can fire multiple times with distinct messages from different order executions.

## Example ​alertcondition()​ alert

The script below demonstrates a simple [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition) call that triggers alerts when the current bar’s [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) is above the value from the previous chart bar. It also uses a [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape) call to indicate each bar where the triggerCondition occurred:

```
//@version=6
indicator("Simple alert demo", overlay = true)
// Create condition to trigger alert.
bool triggerCondition = close > close[1]
// Use `triggerCondition` for the `condition` parameter.
// Define a title for the alert in the menu and a message to send with the alert.
alertcondition(condition = triggerCondition, title = "Example `alertcondition` Alert",
  message = "The example `alertcondition` alert was triggered.")
// Plot a shape when `triggerCondition` is true to visually mark where alerts occur.
plotshape(triggerCondition, "Trigger Condition", shape.xcross, color = color.fuchsia)
```

See [this section](by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md) of the [Alerts](by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md) page to learn more.

## Example ​alert()​ alert

This example uses the vstop() function from our [ta](https://www.tradingview.com/script/BICzyhq0-ta/) library to calculate a volatility stop value and trend information based on the Average True Range ([ATR](https://www.tradingview.com/support/solutions/43000501823-average-true-range-atr/)). The stopValue trails behind the chart’s [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) to form a trend-following system.

The script triggers an alert with an [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) call each time the trend direction changes. The alert’s message is a “series string” that shows the trend’s new direction and the current stop value. An additional alert occurs whenever the stopValue moves in the current trend direction, with a message containing the updated value:
