---
title: "Alerts: Order fill events (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/alerts
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Alerts: Order fill events (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts-8.md
---

# Alerts

> Source: https://www.tradingview.com/pine-script-docs/concepts/alerts · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Alerts: Order fill events (cont. 2).

## Order fill events (cont. 2)

Note that:
- We use the stop parameter in our [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy%7Bdot%7Dentry) calls, which creates stop-buy and stop-sell orders. This entails that buy orders will only execute once price is higher than the high on the bar where the order is placed, and sell orders will only execute once price is lower than the [low] on the bar where the order is placed.
- The up/down arrows which we plot with [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar) are plotted when orders are placed. Any number of bars may elapse before the order is actually executed, and in some cases the order will never be executed because price does not meet the required condition.
- Because we use the same id argument for all buy orders, any new buy order placed before a previous order's condition is met will replace that order. The same applies to sell orders.
- Variables included in the alert_message argument are evaluated when the order is executed, so when the alert triggers.

When the alert_message parameter is used in a strategy's order-generating strategy.* function calls, script users must include the {{strategy.order.alert_message}} placeholder in the “Create Alert” dialog box's “Message” field when creating script alerts on order fill events. This is required so the alert_message argument used in the order-generating strategy.* function calls is used in the message of alerts triggering on each order fill event. When only using the {{strategy.order.alert_message}} placeholder in the “Message” field and the alert_message parameter is present in only some of the order-generating strategy.* function calls in your strategy, an empty string will replace the placeholder in the message of alerts triggered by any order-generating strategy.* function call not using the alert_message parameter.

## Order fill events (cont. 3)

While other placeholders can be used in the “Create Alert” dialog box's “Message” field by users creating alerts on order fill events, they cannot be used in the argument of alert_message.

## ​alertcondition()​ events

The [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition) function allows programmers to create individual alertcondition events in their indicators. One indicator may contain more than one [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition) call. Each call to [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition) in a script will create a corresponding alert selectable in the “Condition” dropdown menu of the “Create Alert” dialog box.

While the presence of [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition) calls in a strategy script will not cause a compilation error, alerts cannot be created from them.

The [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition) function has the following signature:

```

alertcondition(condition, title, message)
```

condition

A “series bool” value (true or false) which determines when the alert will trigger. It is a required argument. When the value is true the alert will trigger. When the value is false the alert will not trigger. Contrary to [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) function calls, [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition) calls must start at column zero of a line, so cannot be placed in conditional blocks.

title

A “const string” optional argument that sets the name of the alert condition as it will appear in the “Create Alert” dialog box's “Condition” field in the charts UI. If no argument is supplied, “Alert” will be used.

message
