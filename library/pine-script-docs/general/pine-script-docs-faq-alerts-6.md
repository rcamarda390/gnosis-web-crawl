---
title: "Alerts: Why aren’t my alerts working? (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/alerts
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Alerts: Why aren’t my alerts working? (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-alerts.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-alerts-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-alerts-7.md
---

# Alerts

> Source: https://www.tradingview.com/pine-script-docs/faq/alerts · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Alerts: Why aren’t my alerts working? (cont. 1).

## Why aren’t my alerts working? (cont. 1)

If a script instance raises a runtime error at some point during its executions, alerts from that instance cannot fire because the error stops the script from continuing to execute its code. Some common issues that can halt alerts include:
- Attempting to store more than 100,000 elements within a [collection](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md)
- Trying to access an item from a collection at an out-of-bounds index
- Referencing historical values of a time series outside its allocated [memory buffer](https://www.tradingview.com/pine-script-docs/error-messages/#the-requested-historical-offset-x-is-beyond-the-historical-buffers-limit-y)
- Using [loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) that take longer than 500 ms to complete their iterations

See [this page](https://www.tradingview.com/pine-script-docs/error-messages/) for additional details about common error messages and troubleshooting tips.

## Why is my alert firing at the wrong time?

Sometimes, alerts may fire when users do not expect according to what their script displays on the chart. [Repainting](by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting.md) is the typical cause of such issues.

A chart’s realtime and historical bars often rely on different [data feeds](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md). Data providers may retroactively adjust the reported values on realtime bars, which the displayed data reflects after users refresh their charts or restart their scripts. Such adjustments can cause discrepancies where a triggered alert’s timing may not align with the script’s output after reloading it.

Scripts may also behave differently on historical and realtime bars, which can lead to repainting. On historical bars, scripts execute once per bar close, whereas on realtime bars, where alerts fire, scripts execute once for each new tick from the data feed. Therefore, if a script behaves differently on those bars, users may see differences between its signals and triggered alerts after reloading the chart.

Below are some common repainting issues that can affect a script’s alerts:

Alerts firing before bar close

Most scripts have [fluid data values](by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting.md) that update after new ticks during an unconfirmed realtime bar and finalize after the bar closes. Consequently, an alert that fires on an open bar may not reflect the final state of the condition after the bar’s confirmation. Set the alert’s frequency to “Once Per Bar Close” to avoid this issue.

Using calc_on_every_tick in strategies

## Why is my alert firing at the wrong time? (cont. 1)

When a strategy script includes calc_on_every_tick = true in its declaration statement or the user selects the “On every tick” option in the “Recalculate” section of the strategy’s [properties](https://www.tradingview.com/support/solutions/43000628599-strategy-properties/), it recalculates on every price update in the realtime data. This behavior can cause strategies to repaint because historical bars do not contain the same information as realtime bars. See [this section](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) of the [Strategies](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) page to learn more.

Incorrect usage of request.security() calls

Using [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) calls to fetch data from alternative timeframes can cause discrepancies on historical bars that scripts cannot reproduce on realtime bars. Ensure you follow the best practices for non-repainting data requests to avoid such discrepancies, especially with higher-timeframe data. See the [Avoiding repainting](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) section of the [Other timeframes and data](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) page and the [Higher-timeframe requests](https://www.tradingview.com/script/W1YpYcOI-Higher-timeframe-requests/) publication from PineCoders for more information.
