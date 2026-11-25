---
title: "Next steps"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/primer/next-steps
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Next steps."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-primer-next-steps-2.md
---

# Next steps

> Source: https://www.tradingview.com/pine-script-docs/primer/next-steps · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Next steps.

After your [first steps](by-subject/pine-script-docs/general/pine-script-docs-primer-first-steps.md) and your [first indicator](by-subject/pine-script-docs/general/pine-script-docs-primer-first-indicator.md), let us explore a bit more of the Pine Script® landscape by sharing some pointers to guide you in your journey to learn Pine Script.

## ”indicators” vs “strategies”

Pine Script [strategies](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) are used to backtest on historical data and forward test on open markets. In addition to indicator calculations, they contain strategy.*() calls to send trade orders to Pine Script’s broker emulator, which can then simulate their execution. Strategies display backtest results in the “Strategy Tester” tab at the bottom of the chart, next to the “Pine Editor” tab.

Pine Script indicators also contain calculations, but cannot be used in backtesting. Because they do not require the broker emulator, they use less resources and will run faster. It is thus advantageous to use indicators whenever you can.

Both indicators and strategies can run in either overlay mode (over the chart’s bars) or pane mode (in a separate section below or above the chart). Both can also plot information in their respective space, and both can generate [alert events](by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md).

## How scripts are executed

A Pine script is not like programs in many programming languages that execute once and then stop. In the Pine Script runtime environment, a script runs in the equivalent of an invisible loop where it is executed once on each bar of whatever chart you are on, from left to right. Chart bars that have already closed when the script executes on them are called historical bars. When execution reaches the chart’s last bar and the market is open, it is on the realtime bar. The script then executes once every time a price or volume change is detected, and one last time for that realtime bar when it closes. That realtime bar then becomes an elapsed realtime bar. Note that when the script executes in realtime, it does not recalculate on all the chart’s historical bars on every price/volume update. It has already calculated once on those bars, so it does not need to recalculate them on every chart tick. See the [Execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) page for more information.

When a script executes on a historical bar, the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) built-in variable holds the value of that bar’s close. When a script executes on the realtime bar, [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) returns the current price of the symbol until the bar closes.

Contrary to indicators, strategies normally execute only once on realtime bars, when they close. They can also be configured to execute on each price/volume update if that is what you need. See the page on [Strategies](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) for more information, and to understand how strategies calculate differently than indicators.
