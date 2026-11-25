---
title: "Non-standard charts data: ​ticker.heikinashi()​ (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/non-standard-charts-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Non-standard charts data: ​ticker.heikinashi()​ (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-non-standard-charts-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-non-standard-charts-data-3.md
---

# Non-standard charts data

> Source: https://www.tradingview.com/pine-script-docs/concepts/non-standard-charts-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Non-standard charts data: ​ticker.heikinashi()​ (cont. 1).

## ​ticker.heikinashi()​ (cont. 1)

Note that:
- We use the [ticker.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_ticker%7Bdot%7Dnew) function first, to create a ticker without extended session information.
- We use that ticker instead of [syminfo.tickerid](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo%7Bdot%7Dtickerid) in our [ticker.heikinashi()](https://www.tradingview.com/pine-script-reference/v6/#fun_ticker%7Bdot%7Dheikinashi) call.
- In our [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request%7Bdot%7Dsecurity) call, we set the gaps parameter’s value to barmerge.gaps_on. This instructs the function not to use previous values to fill slots where data is absent. This makes it possible for it to return [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values outside of regular sessions.
- To be able to see this on the chart, we also need to use a special plot.style_linebr style, which breaks the plots on [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values.

This script plots Heikin-Ashi candles under the chart:

```
//@version=6
indicator("Heikin-Ashi candles")
CANDLE_GREEN = #26A69A
CANDLE_RED   = #EF5350

haTicker = ticker.heikinashi(syminfo.tickerid)
[haO, haH, haL, haC] = request.security(haTicker, timeframe.period, [open, high, low, close])
candleColor = haC >= haO ? CANDLE_GREEN : CANDLE_RED
plotcandle(haO, haH, haL, haC, color = candleColor)

```

Note that:
- We use a [tuple](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) with [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request%7Bdot%7Dsecurity) to fetch four values with the same call.
- We use [plotcandle()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotcandle) to plot our candles. See the [Bar plotting](by-subject/pine-script-docs/general/pine-script-docs-visuals-bar-plotting.md) page for more information.

## ​ticker.renko()​

Renko bars only plot price movements, without taking time or volume into consideration. They look like bricks stacked in adjacent columns. A new brick is only drawn after the price passes the top or bottom by a predetermined amount. The [ticker.renko()](https://www.tradingview.com/pine-script-reference/v6/#fun_ticker%7Bdot%7Drenko) function creates a ticker id which can be used with [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request%7Bdot%7Dsecurity) to fetch Renko values, but there is no Pine Script function to draw Renko bars on the chart:

```
//@version=6
indicator("", "", true)
renkoTicker = ticker.renko(syminfo.tickerid, "ATR", 10)
renkoLow = request.security(renkoTicker, timeframe.period, low)
plot(renkoLow)

```

## ​ticker.linebreak()​

The Line Break chart type displays a series of vertical boxes that are based on price changes. The [ticker.linebreak()](https://www.tradingview.com/pine-script-reference/v6/#fun_ticker%7Bdot%7Dlinebreak) function creates a ticker id which can be used with [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request%7Bdot%7Dsecurity) to fetch “Line Break” values, but there is no Pine Script function to draw such bars on the chart:

```
//@version=6
indicator("", "", true)
lineBreakTicker = ticker.linebreak(syminfo.tickerid, 3)
lineBreakClose = request.security(lineBreakTicker, timeframe.period, close)
plot(lineBreakClose)

```

## ​ticker.kagi()​

Kagi charts are made of a continuous line that changes directions. The direction changes when the price changes beyond a predetermined amount. The [ticker.kagi()](https://www.tradingview.com/pine-script-reference/v6/#fun_ticker%7Bdot%7Dkagi) function creates a ticker id which can be used with [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request%7Bdot%7Dsecurity) to fetch “Kagi” values, but there is no Pine Script function to draw such bars on the chart:

```
//@version=6
indicator("", "", true)
kagiBreakTicker = ticker.linebreak(syminfo.tickerid, 3)
kagiBreakClose = request.security(kagiBreakTicker, timeframe.period, close)
plot(kagiBreakClose)

```
