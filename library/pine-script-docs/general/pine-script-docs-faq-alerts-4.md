---
title: "Alerts: Example ​alert()​ alert (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/alerts
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Alerts: Example ​alert()​ alert (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-alerts.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-alerts-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-alerts-5.md
---

# Alerts

> Source: https://www.tradingview.com/pine-script-docs/faq/alerts · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Alerts: Example ​alert()​ alert (cont. 1).

## Example ​alert()​ alert (cont. 1)

```
//@version=6
indicator("Vstop alert demo", overlay = true)

import TradingView/ta/7 as TVta

// Calculate ATR trailing stop and determine trend direction.
[stopValue, trendUp] = TVta.vStop(close, 20, 2)

// Round the stop value to mintick for accuracy in comparison operators.
float stop = math.round_to_mintick(stopValue)

// Check for trend changes.
bool  trendReversal = trendUp != trendUp[1]
bool  trendToDn     = trendReversal and not trendUp
bool  trendToUp     = trendReversal and     trendUp
// Create color variables for the plot display.
color plotColor     = trendUp ? color.green : color.red
color lineColor     = trendReversal ? color(na) : plotColor

// Plot the stop value on the chart. Plot a circle on trend changes.
plot(stop, "V-Stop", lineColor)
plot(trendReversal ? stop : na, "Trend Change Circle", plotColor, 3, plot.style_circles)

// Convert the stop value to string for use in the alert messages.
string stopStr = str.tostring(stop)

// If the trend changed to up, send a long alert with the initial stop value.
if trendToUp
    alert("Long alert. Stop @ " + stopStr, alert.freq_once_per_bar_close)

// If the trend changed to down, send a short alert with the initial stop value.
if trendToDn
    alert("Short alert. Stop @ " + stopStr, alert.freq_once_per_bar_close)

// If the stop value has progressed, send an alert to update the stop value.
if (trendUp and stop > stop[1] or not trendUp and stop < stop[1]) and not trendReversal
    alert('Update stop to ' + stopStr, alert.freq_once_per_bar_close)
```

See [this section](by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md) of the [Alerts](by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md) page for more information.

## Example strategy alert

This example strategy places a [market order](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) with [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry) and a stop-loss and take-profit (bracket) order with [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit) when a 5-bar moving average crosses over a 10-bar moving average. The stop-loss price is 1% below the current [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) and the take-profit price is 2% above the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close). Order fill alerts occur when the broker emulator fills an entry or exit order. Both [order placement commands](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) include unique alert_message arguments that combine placeholders and “string” representations of the limit and stop values to output details like the trade action, position size, chart symbol, and order prices:
