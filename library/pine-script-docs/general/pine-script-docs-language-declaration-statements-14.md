---
title: "Declaration statements: ​strategy()​ (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/declaration-statements
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Declaration statements: ​strategy()​ (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-13.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-15.md
---

# Declaration statements

> Source: https://www.tradingview.com/pine-script-docs/language/declaration-statements · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Declaration statements: ​strategy()​ (cont. 1).

## ​strategy()​ (cont. 1)

Scripts declared as strategies have several unique characteristics, including the following:
- Strategies are the only scripts that can send [orders](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) to the [broker emulator](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) and display simulated performance results using the [strategy report](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) feature.
- The “Settings” window for strategy scripts features a unique “Properties” tab, where users can customize the [properties](https://www.tradingview.com/support/solutions/43000628599-strategy-properties/) of the strategy simulation. Programmers can specify default properties for this tab via the unique parameters in the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) statement.
- Unlike indicators, strategies cannot run on data for other timeframes. They always use the same timeframe as the chart.
- Strategies cannot create alert triggers using the [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition) function, but they can create them by using calls to the [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) function. Additionally, unlike indicators, they can generate special alerts from [order fill events](by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md).
- Unlike the plots created by indicators or [libraries](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md), strategy plots are not accessible to [source inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) in other scripts.
- Strategies execute differently from indicators or libraries. By default, they execute strictly once per closed bar and do not execute on open bars. However, users can customize a strategy’s [calculation behavior](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) to enable additional executions on open bars or after the broker emulator fills an order.

## ​strategy()​ (cont. 2)

- Strategies must include at least one call to an [order placement command](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), or to a function that creates [plot visuals](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md), [drawing visuals](by-subject/pine-script-docs/general/pine-script-docs-visuals-overview.md), [alert triggers](by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md), or [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md).

The [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) function has the following signature:

```

strategy(title, shorttitle, overlay, format, precision, scale, pyramiding, calc_on_order_fills, calc_on_every_tick, max_bars_back, backtest_fill_limits_assumption, default_qty_type, default_qty_value, initial_capital, currency, slippage, commission_type, commission_value, process_orders_on_close, close_entries_rule, margin_long, margin_short, explicit_plot_zorder, max_lines_count, max_labels_count, max_boxes_count, calc_bars_count, risk_free_rate, use_bar_magnifier, fill_orders_on_standard_ohlc, max_polylines_count, dynamic_requests, behind_chart, calc_on_every_history_tick) → void
```

Because strategies have many of the same features as indicators, the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) function includes most of the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) function’s parameters. The only exceptions are the [timeframe and timeframe_gaps](by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md) parameters, because strategies cannot execute on other timeframes.
