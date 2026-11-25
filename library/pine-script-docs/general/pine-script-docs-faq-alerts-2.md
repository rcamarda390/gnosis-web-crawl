---
title: "Alerts: How alerts activate"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/alerts
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Alerts: How alerts activate."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-alerts.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-alerts-3.md
---

# Alerts

> Source: https://www.tradingview.com/pine-script-docs/faq/alerts · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Alerts: How alerts activate.

## How alerts activate

The [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition) function operates exclusively in an indicator’s [global scope](by-subject/pine-script-docs/general/pine-script-docs-faq-programming.md). Scripts cannot include calls to this function within any local block, such as the indented code within an [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure. The function triggers an alert when its specified condition is true. Users can set the allowed frequency of the alert trigger using the “Frequency” field in the “Create Alert” dialog box.

The [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) function has no condition parameter. Scripts trigger the alerts on any [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) call based on each call’s freq argument. Therefore, programmers typically include such calls within the local scopes of [conditional structures](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md) to control when they execute.

Order fill alert triggers are available from [strategies](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) automatically without requiring extra code. However, programmers can customize the default alert messages. These alerts fire on [order fill events](by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md), which occur when the [broker emulator](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) fills a strategy’s orders.

## Messages

The message parameter of the [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition) function populates the “Message” field of the “Create Alert” dialog box with a default message, which script users can customize to suit their alert needs. It accepts a “const string” argument, meaning its value cannot change after compilation. However, the argument can include [placeholders](https://www.tradingview.com/support/solutions/43000531021-how-to-use-a-variable-value-in-alert/) to make the message’s information dynamic.

The message parameter of the [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) function accepts a “series string” argument, allowing programmers to create dynamic messages that can include “string” representations of a script’s calculated values. Unlike [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition), this function does not populate a “Message” field in the “Create Alert” dialog box, and it does not process placeholders. Programmers can allow users to customize [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) messages by creating [inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) in the script’s settings.

Order fill alerts have a default message that describes a strategy’s order fill event. This default message contains strategy-specific [placeholders](https://www.tradingview.com/support/solutions/43000531021-how-to-use-a-variable-value-in-alert/), which the alert replaces with current strategy information each time it fires. Programmers can override the default message using the //@strategy_alert_message [compiler annotation](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md), which allows text and strategy placeholders, but not script variables. Script users can edit the default message from the “Message” field in the “Create Alert” dialog.

## Messages (cont. 1)

The alert_message parameter in a strategy’s [order placement commands](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) allows programmers to define distinct messages for each order fill event. The parameter accepts “series string” values that can change on each event. To use the values from this parameter in a strategy’s order fill alerts, include the {{strategy.order.alert_message}} placeholder in the //@strategy_alert_message annotation, or include it in the “Message” field when creating an alert.
