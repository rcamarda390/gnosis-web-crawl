---
title: "Debugging: Pine Logs"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/debugging
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Debugging: Pine Logs."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-4.md
---

# Debugging

> Source: https://www.tradingview.com/pine-script-docs/writing/debugging · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Debugging: Pine Logs.

## Pine Logs

Pine Logs are interactive, user-defined messages that scripts can create from within global or local scopes at any point during code executions on the chart’s dataset or requested datasets. They provide a simple, powerful way for programmers to inspect a script’s calculations, logic, and execution flow with human-readable text. Using Pine Logs is the primary, most universal technique for debugging Pine Script code.

Pine Logs do not appear on the chart or in the Data Window. Instead, scripts print logged messages with prefixed date and time information in the dedicated Pine Logs pane. The [inspection](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) and [filtering](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) options in the Pine Logs pane help users analyze and navigate logs efficiently.

To access the pane, select “Pine Logs” from the Pine Editor’s “More” menu or from the “More” menu in the status line of a script on the chart that uses the log.*() functions:

NoticeOnly personal scripts can generate Pine Logs. A published script cannot create logs, even if its source code contains log.*() function calls. Published [libraries](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md) can export functions containing log.*() calls for use in personal scripts, but they cannot generate logs directly.

## Creating logs

Scripts create Pine Logs by calling the functions in the log.* namespace: [log.info()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.info), [log.warning()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.warning), or [log.error()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.error). All these logging functions have the following two signatures:

```

log.*(message) → void

log.*(formatString, arg0, arg1, ...) → void
```

Where:
- The first overload prints the specified “string” message in the Pine Logs pane.
- The second overload creates a [formatted string](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) based on its formatString and additional arguments, similar to [str.format()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format), then displays the resulting text inside the pane.

Each log.*() function has a different logging level, allowing programmers to categorize the messages shown in the Pine Logs pane:
- The [log.info()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.info) function creates a message with the “info” level (gray text).
- The [log.warning()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.warning) function creates a message with the “warning” level (orange text).
- The [log.error()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.error) function creates a message with the “error” level (red text).

This simple script demonstrates the difference between all three log.*() functions. It calls [log.info()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.info), [log.warning()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.warning), and [log.error()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.error) on the first chart bar to print the values of three [literal strings](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) in the Pine Logs pane:
