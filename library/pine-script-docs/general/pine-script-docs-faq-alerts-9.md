---
title: "Alerts: How can I trigger an alert for only the first instance of a condition?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/alerts
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Alerts: How can I trigger an alert for only the first instance of a condition?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-alerts.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-alerts-8.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-alerts-10.md
---

# Alerts

> Source: https://www.tradingview.com/pine-script-docs/faq/alerts · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Alerts: How can I trigger an alert for only the first instance of a condition?.

## How can I trigger an alert for only the first instance of a condition?

Firing an alert only on its first occurrence can help avoid redundant notifications and isolate specific conditions or state changes, which is beneficial in several use cases. For instance, if a user relies on alerts to automate order placement, restricting redundant alerts to their first occurrence can help avoid accidentally placing excessive orders.

For alerts with [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition) triggers, setting them to fire once using the “Only Once” option in the “Create Alert” dialog box is not an optimal solution because it requires manual reactivation each time an alert occurs. Alerts from the [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) function do not have an “Only Once” frequency option. The programmer must use conditional logic to ensure the call executes at the appropriate time.

There are two primary ways to code repeating alerts that fire on only the first instance of a condition:

Using stricter criteria

Rather than relying on a continuous condition like close > ma, which may remain true for multiple consecutive bars, try using a more strict condition like ta.crossover(close, ma). For simple cases, this is the easiest method.

Using state control

More complex scenarios might require controlling and tracking states, which entails setting flags or specific values to signify certain conditions.

The example script below manages separate bullish and bearish states, and it colors the background to represent each state. When a bullish or bearish state first occurs, an [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) call executes and the script plots a triangle on the chart. It also plots smaller triangles to show where other signals occur within a state, which do not trigger additional alerts:

//
