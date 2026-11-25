---
title: "Strategies: ​calc_on_order_fills​ (cont. 6)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: ​calc_on_order_fills​ (cont. 6)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-48.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-50.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: ​calc_on_order_fills​ (cont. 6).

## ​calc_on_order_fills​ (cont. 6)

Note that:
- This script declares the openTime variable using the [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) keyword. If a variable declaration uses this keyword, the variable persists across all executions without resetting to a previous state. The script uses this variable in the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure to limit the placement of new orders to the current bar’s first tick – where the variable’s value does not yet match the current bar’s opening time. To learn more about the behavior of this keyword, refer to the [varip](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) section of the [Variable declarations](https://www.tradingview.com/pine-script-docs/language/variable/declarations/) page.
- This script behaves very differently on realtime bars. Rather than exiting trades at a bar’s exact high, the strategy exits each trade at the bar’s developing high as of the next tick or the current tick, because the final high price on a realtime bar is unknown until after the bar closes.

TipTo enable script executions on historical intrabar ticks without causing this form of lookahead bias, use the “On history bar tick” execution setting rather than “On order fill”. See the [calc_on_every_history_tick](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) section below to learn more.

## ​calc_on_every_history_tick​

The calc_on_every_history_tick parameter of the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement specifies the default behavior of the strategy’s executions on historical bars. This parameter requires a named argument, which includes the parameter’s name and the assigned value (e.g., calc_on_every_history_tick = true). If the value is true, the script executes to update its calculations on every available tick in each historical bar. The default value is false. Script users can override the specified default by selecting the “On history bar tick” checkbox from the [Script execution](https://www.tradingview.com/support/solutions/43000786178/) settings in the “Settings/Properties” tab and at the top of the [strategy report](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md).

NoteThe “On history bar tick” feature is available only to users who have a Premium or Ultimate [plan](https://www.tradingview.com/pricing/). Additionally, the feature requires a standard chart type. If the setting is enabled by default, the strategy raises a runtime error if it is not compatible with the user’s plan or the current chart.

## ​calc_on_every_history_tick​ (cont. 1)

A strategy that uses the “On history bar tick” setting treats historical bars similarly to realtime bars. As the script executes on the available ticks of each historical bar, multiple built-in variables that hold price and volume data for the bar, including [high](https://www.tradingview.com/pine-script-reference/v6/#var_high), [low](https://www.tradingview.com/pine-script-reference/v6/#var_low), [close](https://www.tradingview.com/pine-script-reference/v6/#var_close), and [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume), update on every tick to approximate the progression of values that would have been visible to the strategy when the bar was still open. This behavior helps reduce the risk of [lookahead bias](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) while executing on historical ticks, as the strategy cannot access the final price or volume data for a historical bar before reaching the bar’s closing tick.

NoteThis setting does not affect the behavior of variables that track [bar states](by-subject/pine-script-docs/general/pine-script-docs-concepts-bar-states.md). For example, the value of the [barstate.isconfirmed](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.isconfirmed) variable is always true on historical bars. It never changes to false during the executions across a historical bar’s intrabar ticks while the “On history bar tick” setting is active.
