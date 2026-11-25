---
title: "Execution model: Realtime bars"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/execution-model
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Execution model: Realtime bars."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-4.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-execution-model-6.md
---

# Execution model

> Source: https://www.tradingview.com/pine-script-docs/language/execution-model · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Execution model: Realtime bars.

## Realtime bars

When a script first runs on a chart, all closed bars in the accessed dataset are historical bars. These bars represent data for elapsed time periods where the final price and volume are confirmed. All indicators execute once per historical bar.

When the rightmost bar on the chart is open, it is a realtime bar. Unlike a historical bar, whose values are final, a realtime bar updates its values as new price or volume data becomes available. After the bar closes, it becomes an elapsed realtime bar, which is then no longer subject to change as the script runs.

Because the final values for a realtime bar are unknown until the bar closes, an indicator executes differently on that bar than it does on historical bars. The script executes not once, but repeatedly on the realtime bar – once for each new update (tick) – to recalculate its results using the latest data.

Note

On the open realtime bar, variables such as [high](https://www.tradingview.com/pine-script-reference/v6/#var_high), [low](https://www.tradingview.com/pine-script-reference/v6/#var_low), [close](https://www.tradingview.com/pine-script-reference/v6/#var_close), and [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume) hold the latest available values for the bar. These values do not represent confirmed data for the bar until the script executes on that bar’s closing tick.

Scripts can identify historical and realtime bars, and whether a realtime bar’s data is confirmed, by using the [barstate.ishistory](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.ishistory), [barstate.isrealtime](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.isrealtime), and [barstate.isconfirmed](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.isconfirmed) variables. See the [Bar states](by-subject/pine-script-docs/general/pine-script-docs-concepts-bar-states.md) page to learn more.

## Realtime bars (cont. 1)

Before each recalculation on the realtime bar, the data for a script’s variables, expressions, and outputs on that bar is cleared, or reset. We refer to this process as rollback. The purpose of rollback is to revert the script to the same confirmed state it had when the realtime bar opened. This process ensures that the script’s calculations for the bar operate only on the latest available data, without relying on temporary data from the bar’s previous ticks.

NoticeA variable can escape rollback and persist across all ticks within a bar if its declaration includes the [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) keyword. This behavior is helpful for calculations that require data from before a bar’s closing tick. However, it can also cause [repainting](by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting.md), because the ticks that occur before a realtime bar’s close become unavailable after the script reloads. Refer to the [Declaration modes](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) section of the [Variable declarations](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) page to learn more about this keyword.
