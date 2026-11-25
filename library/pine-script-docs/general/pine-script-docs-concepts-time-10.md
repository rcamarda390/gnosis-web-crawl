---
title: "Time: ​time​ and ​time_close​ variables (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: ​time​ and ​time_close​ variables (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-9.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-11.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: ​time​ and ​time_close​ variables (cont. 3).

## ​time​ and ​time_close​ variables (cont. 3)

Time-based charts have bars that typically open and close at regular, predictable times within a session. Thanks to this predictability, [time_close](https://www.tradingview.com/pine-script-reference/v6/#var_time_close) can accurately represent the expected closing time of an open bar on a time-based chart, as shown on the last bar in the example above.

In contrast, the bars on [tick charts](https://www.tradingview.com/support/solutions/43000709225/) and price-based charts (all [non-standard charts](by-subject/pine-script-docs/general/pine-script-docs-concepts-non-standard-charts-data.md) excluding [Heikin Ashi](https://www.tradingview.com/support/solutions/43000619436/)) cover irregular time intervals. Tick charts construct bars based on successive ticks in the data feed, and price-based charts construct bars based on significant price movements. The time it takes for new ticks or price changes to occur is unpredictable. As such, the [time_close](https://www.tradingview.com/pine-script-reference/v6/#var_time_close) value is [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) on the open realtime bars of these charts.

The following script uses the [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) and [time_close](https://www.tradingview.com/pine-script-reference/v6/#var_time_close) variables with [str.tostring()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.tostring) and [str.format_time()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format_time) to create strings containing bar opening and closing [UNIX timestamps](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) and [formatted](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) date-time representations, which it displays in [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) at each bar’s [high](https://www.tradingview.com/pine-script-reference/v6/#var_high) and [low](https://www.tradingview.com/pine-script-reference/v6/#var_low) prices.

## ​time​ and ​time_close​ variables (cont. 4)

When applied to a [Renko](https://www.tradingview.com/support/solutions/43000502284/) chart, which forms new bars based on price movements, the labels show correct results on all historical bars. However, the last bar has a [time_close](https://www.tradingview.com/pine-script-reference/v6/#var_time_close) value of [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) because the future closing time is unpredictable. Consequently, the bar’s closing time label shows a timestamp of "NaN" and an incorrect date and time:
