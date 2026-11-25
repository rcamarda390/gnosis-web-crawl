---
title: "Repainting: Repainting ​request.security()​ calls"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/repainting
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Repainting: Repainting ​request.security()​ calls."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting-4.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting-6.md
---

# Repainting

> Source: https://www.tradingview.com/pine-script-docs/concepts/repainting · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Repainting: Repainting ​request.security()​ calls.

## Repainting ​request.security()​ calls

The [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) function behaves differently on historical and realtime bars. On historical bars, it only returns confirmed values from its requested context, wheras it can return unconfirmed values on realtime bars. When the script restarts its execution, the bars that had a realtime state become historical bars, and will therefore only contain the values it confirmed on those bars. If the values returned by [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) fluctuate on realtime bars without confirmation from the context, the script will repaint them when it restarts its execution. See the [Historical and realtime behavior](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) section of the [Other timeframes and data](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) page for a detailed explanation.

One can ensure higher-timeframe data requests only return confirmed values on all bars, regardless of bar state, by offsetting the expression argument by at least one bar with the history-referencing operator [ [] ](https://www.tradingview.com/pine-script-reference/v6/#op_%5B%5D) and using [barmerge.lookahead_on](https://www.tradingview.com/pine-script-reference/v6/#var_barmerge.lookahead_on) for the lookahead argument in the [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call, as explained [here](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md).

## Repainting ​request.security()​ calls (cont. 1)

The script below demonstrates the difference between repainting and non-repainting HTF data requests. It contains two [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) calls. The first function call requests [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) data from the higherTimeframe without additional specification, and the second call requests the same series with an offset and [barmerge.lookahead_on](https://www.tradingview.com/pine-script-reference/v6/#var_barmerge.lookahead_on).

As we see on all realtime bars (the ones with an orange background), the repaintingClose series contains values that fluctuate without confirmation from the higherTimeframe context, meaning the results will repaint after the script restarts its executions. The nonRepaintingClose, on the other hand, behaves the same on realtime and historical bars, i.e., it only changes its value when new, confirmed data is available:
