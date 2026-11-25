---
title: "Debugging: Custom code filters (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/debugging
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Debugging: Custom code filters (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-8.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-10.md
---

# Debugging

> Source: https://www.tradingview.com/pine-script-docs/writing/debugging · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Debugging: Custom code filters (cont. 2).

## Custom code filters (cont. 2)

Note that:
- The input.*() calls assigned to the filterLogsInput, logStartInput, and logEndInput variables include a group argument to group the inputs in the “Settings/Inputs” tab.
- Users can adjust time input values directly on the chart by selecting the script’s status line and moving the displayed time markers with the mouse pointer. Additionally, users can select “Reset points” in the script’s “More” menu to clear the inputs and choose new values.
- The formatString argument of the [log.info()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.info) call uses the Em Space character (U+2003) to align the represented values vertically in the logged text. In contrast to the standard space and tab characters, leading or repeated Em and En spaces are not removed from the Pine Logs pane’s displayed messages.

## Pine drawings

Pine’s [drawing types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) create chart drawings with specified properties. Scripts can place drawings at any valid chart location during code executions on any bar. Programmers can use these types in a script’s global or local scopes to visualize numeric data, conditions, colors, and strings on the chart. The flexibility of Pine drawings makes them helpful for debugging scripts when other methods do not suffice, namely when a programmer wants to inspect information graphically outside the [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) pane.

However, before debugging a script using drawings, it is crucial to note the following limitations:
- The expression argument of a request.*() call cannot depend on code that creates or modifies drawings. Likewise, an indicator that specifies another context in its declaration statement cannot create drawings from anywhere in the code. To debug code that executes on requested data, use [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) instead.
- In contrast to Pine Logs, drawings do not have built-in navigation features. Therefore, users must manually scroll across the chart to inspect drawings created on specific bars.
- Scripts can maintain only a limited number of objects of each drawing type. When the number of drawings exceeds the limit, Pine’s garbage collector automatically removes the oldest ones.

The sections below explain some simple debugging methods using [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) and [tables](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md). These drawings, especially labels, are the most effective for on-chart debugging because they can use dynamic [strings](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) to express information from other data types as custom text.
