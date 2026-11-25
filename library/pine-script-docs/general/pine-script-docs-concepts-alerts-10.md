---
title: "Alerts: Avoiding repainting with alerts"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/alerts
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Alerts: Avoiding repainting with alerts."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts-9.md
---

# Alerts

> Source: https://www.tradingview.com/pine-script-docs/concepts/alerts · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Alerts: Avoiding repainting with alerts.

## Avoiding repainting with alerts

The most common instances of repainting traders want to avoid with alerts are ones where they must prevent an alert from triggering at some point during the realtime bar when it would not have triggered at its close. This can happen when these conditions are met:
- The calculations used in the condition triggering the alert can vary during the realtime bar. This will be the case with any calculation using high, low or close, for example, which includes almost all built-in indicators. It will also be the case with the result of any [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request%7Bdot%7Dsecurity) call using a higher timeframe than the chart's, when the higher timeframe's current bar has not closed yet.
- The alert can trigger before the close of the realtime bar, so with any frequency other than “Once Per Bar Close”.

The simplest way to avoid this type of repainting is to configure the triggering frequency of alerts so they only trigger on the close of the realtime bar. There is no panacea; avoiding this type of repainting always entails waiting for confirmed information, which means the trader must sacrifice immediacy to achieve reliability.

Note that other types of repainting such as those documented in our [Repainting](by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting.md) section may not be preventable by simply triggering alerts on the close of realtime bars.

[

Next

#### Bar states](/pine-script-docs/concepts/bar-states)

## On this page[

- Introduction](#introduction)[
- Background](#background)[
- Which type of alert is best?](#which-type-of-alert-is-best)[
- Script alerts](#script-alerts)[
- alert() function events](#alert-function-events)[
- Using all alert() calls](#using-all-alert-calls)[
- Using selective alert() calls](#using-selective-alert-calls)[
- In strategies](#in-strategies)[
- Order fill events](#order-fill-events)[
- alertcondition() events](#alertcondition-events)[
- Using one condition](#using-one-condition)[
- Using compound conditions](#using-compound-conditions)[
- Placeholders](#placeholders)[
- Avoiding repainting with alerts](#avoiding-repainting-with-alerts)
