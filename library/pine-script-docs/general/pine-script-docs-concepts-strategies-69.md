---
title: "Strategies: Strategy alerts"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: Strategy alerts."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-68.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-70.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: Strategy alerts.

## Strategy alerts

Pine Script indicators (not strategies) have two different mechanisms to set up custom alert conditions: the [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition) function, which defines a separate alert trigger per function call, and the [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) function, which defines a single alert trigger based on all calls in the code, but provides greater flexibility in the number of calls, alert messages, etc.

Pine Script strategies cannot create alert triggers using the [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition) function, but they can create triggers with the [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) function. Additionally, each [order placement command](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) comes with its own built-in alert functionality that does not require any additional code to implement. As such, any strategy that uses an order placement command can issue alerts upon order execution. The precise mechanics of such built-in strategy alerts are described in the [Order Fill events](by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md) section of the [Alerts](by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md) page.

If a strategy uses both the [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) function and functions that create orders in the same script, the “Create Alert” dialog box provides a choice between the conditions to use as a trigger: [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) events, order fill events, or both.

## Strategy alerts (cont. 1)

For many trading strategies, the delay between a triggered alert and a live trade can be a critical performance factor. By default, strategy scripts execute [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) function calls only on the close of realtime bars, as if they used the [alert.freq_once_per_bar_close](https://www.tradingview.com/pine-script-reference/v6/#const_alert.freq_once_per_bar_close) frequency, regardless of the freq argument in the call. Users can change the allowed alert frequency by enabling the “On realtime bar tick” or “On order fill” [Script execution](https://www.tradingview.com/support/solutions/43000786178/) setting. See the [Altering calculation behavior](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) section above to learn more about these settings.

Order fill alert triggers do not suffer the same limitations as the triggers from [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) calls. Alerts from order fill events execute immediately, regardless of the script’s execution settings. Therefore, they are often more suitable for sending alerts to third parties for automation. Users can specify the default message for order fill alerts by using the //@strategy_alert_message compiler annotation. The text included in the annotation populates the “Message” field in the “Create alert” dialog box.

The following script shows a simple example of a default order fill alert message. Above the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement, the script includes the //@strategy_alert_message annotation with [placeholders](https://www.tradingview.com/support/solutions/43000531021-how-to-use-a-variable-value-in-alert/) for the trade action, current position size, ticker name, and fill price values in the message text:
