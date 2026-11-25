---
title: "Other timeframes and data: ​lookahead​ (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: ​lookahead​ (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-8.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: ​lookahead​ (cont. 1).

## ​lookahead​ (cont. 1)

The following scenarios are cases where enabling lookahead is acceptable in a request.*() call:
- The expression argument in a [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call includes a historical offset (e.g., close[1]), which prevents the function from requesting future values that it would not have access to on a realtime basis.
- The timeframe argument of the call represents the same timeframe as that of the chart on which the script executes, i.e., [timeframe.period](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.period).
- The function call requests data from an intrabar timeframe, i.e., a timeframe smaller than the [timeframe.period](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.period). See the [Lower-timeframes](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) section for more information.

NoticeScripts that use [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) calls with lookahead to leak future data into the past are extremely misleading. As such, they are not allowed as script publications. Although the results of such a script might look great across history due to its apparent aquisition of prescience, those results are unrealistic because the retrieved data was not knowable at the time of each bar. Furthermore, the same behavior is impossible to reproduce on realtime bars. Therefore, before [publishing a script](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) to share it with others, ensure that its requests do not mislead traders by using future data on historical bars.

## ​lookahead​ (cont. 2)

This example demonstrates how the lookahead parameter affects the behavior of higher-timeframe data requests and why enabling lookahead in [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) without offsetting the expression is misleading. The script calls [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) to get the HTF [high](https://www.tradingview.com/pine-script-reference/v6/#var_high) price for the current chart’s symbol in three different ways and [plots](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md) the resulting series on the chart for comparison.

The first call uses [barmerge.lookahead_off](https://www.tradingview.com/pine-script-reference/v6/#var_barmerge.lookahead_off) (default), and the others use [barmerge.lookahead_on](https://www.tradingview.com/pine-script-reference/v6/#var_barmerge.lookahead_on). However, the third [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call also offsets its expression using the history-referencing operator [ [] ](https://www.tradingview.com/pine-script-reference/v6/#op_%5B%5D) to avoid leaking future data into the past.

As we see on the chart, the [plot](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) of the series requested using [barmerge.lookahead_on](https://www.tradingview.com/pine-script-reference/v6/#var_barmerge.lookahead_on) without an offset ([fuchsia](https://www.tradingview.com/pine-script-reference/v6/#var_color.fuchsia) line) shows final HTF [high](https://www.tradingview.com/pine-script-reference/v6/#var_high) prices before they are actually available on historical bars, whereas the other two calls do not:
