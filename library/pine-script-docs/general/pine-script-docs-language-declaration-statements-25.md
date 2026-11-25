---
title: "Declaration statements: ​use_bar_magnifier​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/declaration-statements
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Declaration statements: ​use_bar_magnifier​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-24.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-26.md
---

# Declaration statements

> Source: https://www.tradingview.com/pine-script-docs/language/declaration-statements · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Declaration statements: ​use_bar_magnifier​.

## ​use_bar_magnifier​

The use_bar_magnifier parameter of the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement specifies whether the strategy enables high [historical bar detail](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) by default. Users can override the specified default via the [Bar detalization](https://www.tradingview.com/support/solutions/43000786180/) settings in the strategy’s “Settings/Properties” tab and at the top of the [strategy report](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md). If the value is true, the broker emulator retrieves available prices from a lower timeframe by default for more precise intrabar order fills on historical bars. If the argument is false (default), the broker emulator relies on default assumptions about intrabar price movement rather than using prices from a lower timeframe. See the [Broker emulator](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) section of the [Strategies](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) page to learn more about this feature.

NoteHigh historical bar detail is available only to accounts with Premium and Ultimate plans. Lower-tier plans cannot use it, regardless of whether the declaration statement includes use_bar_magnifier = true.

## ​fill_orders_on_standard_ohlc​

The fill_orders_on_standard_ohlc parameter of the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement specifies whether the broker emulator fills the strategy’s orders using actual prices by default when the strategy executes on a [Heikin Ashi chart](https://www.tradingview.com/support/solutions/43000619436-understanding-heikin-ashi-charts/). Users can activate or deactivate the feature via the “Heikin Ashi mode” input in the strategy’s “Settings/Properties” tab. If the value is false, the emulator fills the strategy’s orders using the chart’s synthetic prices by default. If true, it fills the orders using the actual open, high, low, and close prices from a standard chart dataset for more realistic results. The default argument is false.

NoticeThis feature does not affect backtests on other non-standard charts, such as [Renko](https://www.tradingview.com/support/solutions/43000502284-understanding-renko-charts/) or [Kagi](https://www.tradingview.com/support/solutions/43000502272-learn-to-use-kagi-charts/). A strategy always uses the chart’s synthetic prices when executing on those chart types, and therefore produces unreliable results, regardless of the specified fill_orders_on_standard_ohlc argument. See the [Strategy produces unrealistic results on non-standard chart types](https://www.tradingview.com/support/solutions/43000481029-strategy-produces-unrealistic-results-on-non-standard-chart-types-heikin-ashi-renko-etc/) article in our Help Center to learn more.
