---
title: "Declaration statements: ​indicator()​ (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/declaration-statements
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Declaration statements: ​indicator()​ (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-3.md
---

# Declaration statements

> Source: https://www.tradingview.com/pine-script-docs/language/declaration-statements · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Declaration statements: ​indicator()​ (cont. 1).

## ​indicator()​ (cont. 1)

Indicators have several distinct characteristics, including the following:
- Indicators are the only scripts that can use alert triggers from calls to both the [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) and [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition) functions.
- Unlike [strategies](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), indicators cannot use any strategy.* built-ins or simulate trades.
- Unlike [libraries](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md), indicators cannot export code for use in other scripts. However, other scripts that include [source inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) can retrieve values from an indicator’s plots created by [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) calls.
- The [Pine Screener](https://www.tradingview.com/support/solutions/43000742436-tradingview-pine-screener-key-features-and-requirements/) is compatible with indicators only. The screener can display plotted values from an indicator’s [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) function calls, and filter the results using data from other [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) or [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition) calls.
- Indicators always execute once per bar on historical bars, and once per data feed update (tick) on [realtime bars](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md).
- Indicators must include at least one call to a function that creates one of the following outputs: [plot visuals](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md), [drawing visuals](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md), [alert triggers](by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md), or [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md).

## ​indicator()​ (cont. 2)

The signature for the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) function is as follows:

```

indicator(title, shorttitle, overlay, format, precision, scale, max_bars_back, timeframe, timeframe_gaps, explicit_plot_zorder, max_lines_count, max_labels_count, max_boxes_count, calc_bars_count, max_polylines_count, dynamic_requests, behind_chart) → void
```

The following sections explain the parameters of the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) declaration statement and how they work.

NoteAll the parameters described below, excluding [timeframe and timeframe_gaps](by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md), also apply to the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) function.
