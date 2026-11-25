---
title: "Repainting: Starting points"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/repainting
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Repainting: Starting points."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting-8.md
---

# Repainting

> Source: https://www.tradingview.com/pine-script-docs/concepts/repainting · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Repainting: Starting points.

## Starting points

Scripts begin executing on the chart's first historical bar, and then execute on each bar sequentially, as is explained in this manual's page on Pine Script's [execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md). If the first bar changes, then the script will often not calculate the same way it did when the dataset began at a different point in time.

The following factors have an impact on the quantity of bars you see on your charts, and their starting point:
- The type of account you hold
- The historical data available from the data supplier
- The alignment requirements of the dataset, which determine its starting point

These are the account-specific bar limits:
- 40000 historical bars for the Ultimate plan.
- 25000 historical bars for the Expert plan.
- 20000 historical bars for the Premium plan.
- 10000 historical bars for Essential and Plus plans.
- 5000 historical bars for other plans.

Starting points are determined using the following rules, which depend on the chart's timeframe:
- Tick-based timeframes: return the exact number of bars based on the plan.
- Second-based timeframes: aligns to the beginning of a day.
- 1 - 14 minutes: aligns to the beginning of a week.
- 15 - 29 minutes: aligns to the beginning of a month.
- 30 - 1439 minutes: aligns to the beginning of a year.
- 1440 minutes and higher: aligns to the first available historical data point.

## Starting points (cont. 1)

As time goes by, these factors cause your chart's history to start at different points in time. This often has an impact on your scripts calculations, because changes in calculation results in early bars can ripple through all the other bars in the dataset. Using functions like [ta.valuewhen()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta%7Bdot%7Dvaluewhen), [ta.barssince()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta%7Bdot%7Dbarssince) or [ta.ema()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta%7Bdot%7Dema), for example, will yield results that vary with early history.

## Revision of historical data

Historical and realtime bars are built using two different data feeds supplied by exchanges/brokers: historical data, and realtime data. When realtime bars elapse, exchanges/brokers sometimes make what are usually small adjustments to bar prices, which are then written to their historical data. When the chart is refreshed or the script is re-executed on those elapsed realtime bars, they will then be built and calculated using the historical data, which will contain those usually small price revisions, if any have been made.

Historical data may also be revised for other reasons, e.g., for stock splits.

[

Previous

#### Other timeframes and data](/pine-script-docs/concepts/other-timeframes-and-data)[

Next

#### Sessions](/pine-script-docs/concepts/sessions)

## On this page[

- Introduction](#introduction)[
- For script users](#for-script-users)[
- For Pine Script programmers](#for-pine-script-programmers)[
- Historical vs realtime calculations](#historical-vs-realtime-calculations)[
- Fluid data values](#fluid-data-values)[
- Repainting request.security() calls](#repainting-requestsecurity-calls)[
- Using request.security() at lower timeframes](#using-requestsecurity-at-lower-timeframes)[
- Future leak with request.security()](#future-leak-with-requestsecurity)[
- varip](#varip)[
- Bar state built-ins](#bar-state-built-ins)[
- timenow](#timenow)[
- Strategies](#strategies)[
- Plotting in the past](#plotting-in-the-past)[
- Dataset variations](#dataset-variations)[
- Starting points](#starting-points)[
- Revision of historical data](#revision-of-historical-data)
