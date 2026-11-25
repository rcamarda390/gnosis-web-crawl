---
title: "Release notes: May 2024 (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: May 2024 (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-18.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-20.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: May 2024 (cont. 2).

## May 2024 (cont. 2)

Our new [Pine Profiler](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) is a powerful utility that analyzes the executions of all significant code in a script and displays helpful performance information next to the code lines inside the Pine Editor. The [Profiler](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md)'s information provides insight into a script's runtime, the distribution of runtime across significant code regions, and the number of times each code region executes. With these insights, programmers can effectively pinpoint performance bottlenecks and ensure they focus on [optimizing](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) their code where it truly matters when they need to improve execution times.

See the new [Profiling and optimization](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) page to learn more about the Profiler, how it works, and how to use it to analyze a script's performance and identify optimization opportunities.

#### Pine Editor improvements

When opening the detached Pine Editor from a tab with a chart, it now links directly to that tab, as indicated by the “Linked” status and green icon in the bottom-right corner. While linked, the “Add to chart”, “Update on chart”, and “Apply to entire layout” buttons affect the charts on the main tab.

The detached Pine Editor now includes the Pine console.

## April 2024

We've added a new parameter to the [plot()](https://www.tradingview.com/pine-script-reference/v5/#fun_plot), [plotchar()](https://www.tradingview.com/pine-script-reference/v5/#fun_plotchar), [plotcandle()](https://www.tradingview.com/pine-script-reference/v5/#fun_plotcandle), [plotbar()](https://www.tradingview.com/pine-script-reference/v5/#fun_plotbar), [plotarrow()](https://www.tradingview.com/pine-script-reference/v5/#fun_plotarrow), [plotshape()](https://www.tradingview.com/pine-script-reference/v5/#fun_plotshape), and [bgcolor()](https://www.tradingview.com/pine-script-reference/v5/#fun_bgcolor) functions:
- force_overlay - If true, the output will display on the main chart pane, even when the script occupies a separate pane.

## March 2024

The syminfo.* namespace features a new built-in variable:
- [syminfo.expiration_date](https://www.tradingview.com/pine-script-reference/v5/#var_syminfo.expiration_date) - On non-continuous futures symbols, returns a UNIX timestamp representing the start of the last day of the current contract.

The [time()](https://www.tradingview.com/pine-script-reference/v5/#fun_time) and [time_close()](https://www.tradingview.com/pine-script-reference/v5/#fun_time_close) functions have a new parameter:
- bars_back - If specified, the function will calculate the timestamp from the bar N bars back relative to the current bar on its timeframe. It can also calculate the expected time of a future bar up to 500 bars away if the argument is a negative value. Optional. The default is 0.
