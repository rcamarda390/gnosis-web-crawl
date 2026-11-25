---
title: "Debugging: Creating logs (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/debugging
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Debugging: Creating logs (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-4.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-6.md
---

# Debugging

> Source: https://www.tradingview.com/pine-script-docs/writing/debugging · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Debugging: Creating logs (cont. 3).

## Creating logs (cont. 3)

Note that:
- Programmers can use [barstate.isconfirmed](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.isconfirmed) in the conditions that trigger log.*() calls to allow logs for any realtime bar only once, on its closing tick, as shown in the example code.
- Users can pause realtime logs by selecting the “Disable logging” button at the top of the Pine Logs pane.
- Allowing logging on any tick of an open bar can result in a large number of logged messages over time. Therefore, we recommend including unique information in the messages or using different logging levels for easy filtering from the Pine Logs pane.
- The Pine Logs pane can display the most recent 10,000 logs for historical bars. If a programmer needs to view earlier logs, they can add logic in the code to filter specific log.*() calls. See the [Custom code filters](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) section for an example.

The following sections use the example script above to demonstrate the Pine Logs pane’s log [inspection](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) and [filtering](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) features.

## Inspecting logs

When a script generates a log by calling any log.*() function call, the Pine Logs pane automatically prefixes the logged message with an [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601#Combined_date_and_time_representations) timestamp representing the log’s assigned time, expressed in the [chart’s time zone](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md). The timestamp prefixed to a log on a historical bar represents the bar’s opening time, whereas the timestamp for a realtime log represents the system time of the log event:

Additionally, each log includes “Source code” and “Scroll to bar” options, which appear when hovering over the message in the Pine Logs pane. These features provide convenient ways for users to inspect and verify a log’s conditions:

The “Source code” option opens the script in the Pine Editor and highlights the code line containing the specific log.*() call that triggered the log event:

The “Scroll to bar” option navigates the chart to the bar where the log.*() call occurred, then displays a temporary label above the bar, containing its date and time information:

Note that:
- The label’s time information depends on the chart’s timeframe. For example, the label on a “1D” chart contains only the weekday and date, whereas the label on an intraday chart also includes the time of day.

It’s important to note that every script on the chart that generates logs maintains an independent log history. The Pine Logs pane shows logs for only one script at a time. To inspect the logs from a specific script when multiple are on the chart, select its title from the dropdown menu at the top of the pane:

## Filtering logs

The Pine Logs pane displays up to 10,000 logged messages from script executions on historical bars. It then appends a new log for each log.*() call executed on any realtime tick.

To help users navigate high volumes of logs efficiently, the pane includes filters that isolate logs based on [logging level](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md), [start date and time](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md), or [search queries](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md). Users can apply these log filters individually or in combination to show only the messages that meet specific criteria. The filters are accessible from the icons below the “x” in the top-right portion of the pane:

For custom filtering options, programmers can use conditional logic to activate specific log.*() calls selectively across a script’s executions. See the [Custom code filters](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) section below to learn more.
