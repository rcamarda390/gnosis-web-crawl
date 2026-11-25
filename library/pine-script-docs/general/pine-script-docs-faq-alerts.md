---
title: "Alerts"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/alerts
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Alerts."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-alerts-2.md
---

# Alerts

> Source: https://www.tradingview.com/pine-script-docs/faq/alerts · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Alerts.

## How do I make an alert available from my script?

In indicator scripts, there are two ways to define triggers for [alerts](by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md):
- Using the [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition) function
- Using the [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) function

In strategy scripts, there are also two ways to define alert triggers:
- Using the [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) function
- Using [order fill events](by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md)

These methods make alert triggers available but do not create alerts directly. Users must create alerts using a script’s alert triggers by selecting the appropriate trigger in the “Condition” dropdown of the “Create Alert” dialog box.

Programmers can define multiple alert triggers of one or more types in a script.

## Usability

Any script can include calls to the [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition) and [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) functions within their code. However, [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition) calls have no effect unless the script is an indicator. [Libraries](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md) can export functions containing [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) calls, but they cannot issue alert triggers directly.

[Order fill](by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md) alert triggers are available only from [strategies](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md).

## Options for creating alerts

Each [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition) call in an indicator script defines one distinct trigger and one corresponding option in the “Condition” dropdown menu of the “Create Alert” dialog box. If the user wants multiple alerts, they must create each one separately.

By contrast, if a script includes one or more [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) function calls, only one option appears in the “Condition” dropdown menu, titled “Any alert() function call”. Selecting this option creates a single alert that activates based on the occurrences of any executed [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) call.

Similarly, for strategy scripts, the “Order fills and and alert() function calls” or “Order fills only” option in the “Condition” dropdown menu creates an alert that fires when any [order fill event](by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md) occurs.
