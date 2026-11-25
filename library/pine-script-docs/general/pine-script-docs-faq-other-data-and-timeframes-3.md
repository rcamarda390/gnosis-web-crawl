---
title: "Other data and timeframes: Higher timeframes"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/other-data-and-timeframes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other data and timeframes: Higher timeframes."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-other-data-and-timeframes.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-other-data-and-timeframes-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-other-data-and-timeframes-4.md
---

# Other data and timeframes

> Source: https://www.tradingview.com/pine-script-docs/faq/other-data-and-timeframes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other data and timeframes: Higher timeframes.

## Higher timeframes

Values from a higher timeframe (HTF) often repaint because a [historical bar](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) on the chart might include data from a [realtime bar](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) on the HTF. Realtime values can change throughout the bar; for example, the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) price reflects the latest price update in a realtime bar. When the HTF bar closes and its values become fixed, the relevant historical chart bars change to adjust to the fixed HTF values. This behavior is described in the [Historical and realtime behavior](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) section of the User Manual. Users expect historical bars not to change, which is one reason why repainting is such a concern.

To prevent repainting, use confirmed values that remain consistent across all bars. The most robust method is to offset all expressions by 1. For example, instead of close, which is equivalent to close[0], use close[1]. The [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call must also use [barmerge.lookahead_on](https://www.tradingview.com/pine-script-reference/v6/#const_barmerge.lookahead_on). This method returns data that is up to one HTF bar “late”, and is thus not subject to change.

NoticeNeglecting to offset the expression argument in an HTF request causes lookahead bias on historical bars. See the [lookahead](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) section of the [Other timeframes and data](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) page and the [Repainting](by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting.md) page’s section about [future leak](by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting.md) to learn more.

## Higher timeframes (cont. 1)

The following example script demonstrates the use of a single bar offset to the expression argument and [barmerge.lookahead_on](https://www.tradingview.com/pine-script-reference/v6/#const_barmerge.lookahead_on) in [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) to ensure that the data behaves the same on historical and realtime bars. The script calls [runtime.error()](https://www.tradingview.com/pine-script-reference/v6/#fun_runtime.error) to trigger a custom runtime error if the chart’s timeframe exceeds or matches the daily timeframe, to prevent the return of inaccurate values.

```
//@version=6
indicator("HTF close" , overlay = true)
float dailyClose = request.security(syminfo.tickerid, "1D", close[1], lookahead = barmerge.lookahead_on)
plot(dailyClose)
if timeframe.in_seconds() >= timeframe.in_seconds("1D")
    runtime.error("Chart timeframe must be less than 1D.")
```

See the [Avoiding repainting](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) section of the User Manual for more information.
