---
title: "Alerts: Which type of alert is best?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/alerts
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Alerts: Which type of alert is best?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts-3.md
---

# Alerts

> Source: https://www.tradingview.com/pine-script-docs/concepts/alerts · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Alerts: Which type of alert is best?.

## Which type of alert is best?

For Pine Script programmers, the [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) function will generally be easier and more flexible to work with. Contrary to [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition), it allows for dynamic alert messages, works in both indicators and strategies and the programmer decides on the frequency of [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) events.

While [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) calls can be generated on any logic programmable in Pine, including when orders are sent to the broker emulator in strategies, they cannot be coded to trigger when orders are executed (or filled) because after orders are sent to the broker emulator, the emulator controls their execution and does not report fill events back to the script directly.

When a script user wants to generate an alert on a strategy's order fill events, he must include those events when creating a script alert on the strategy in the “Create Alert” dialog box. No special code is required in scripts for users to be able to do this. The message sent with order fill events can, however, be customized by programmers through use of the alert_message parameter in order-generating strategy.*() function calls. A combination of [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) calls and the use of custom alert_message arguments in order-generating strategy.*() calls should allow programmers to generate alert events on most conditions occurring in their script's execution.

The [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition) function remains in Pine Script for backward compatibility, but it can also be used advantageously to generate distinct alerts available for selection as individual items in the “Create Alert” dialog box's “Condition” field.

## Script alerts

When a script user creates a script alert using the “Create Alert” dialog box, the events able to trigger the alert will vary depending on whether the alert is created from an indicator or a strategy.

A script alert created from an indicator will trigger when:
- The indicator contains [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) calls.
- The code's logic allows a specific [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) call to execute.
- The frequency specified in the [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) call allows the alert to trigger.

A script alert created from a strategy can trigger on alert() function calls, on order fill events, or both. The script user creating an alert on a strategy decides which type of events he wishes to include in his script alert. While users can create a script alert on order fill events without the need for a strategy to include special code, it must contain [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) calls for users to include alert() function calls in their script alert.
