---
title: "Non-standard charts data: ​ticker.pointfigure()​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/non-standard-charts-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Non-standard charts data: ​ticker.pointfigure()​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-non-standard-charts-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-non-standard-charts-data-2.md
---

# Non-standard charts data

> Source: https://www.tradingview.com/pine-script-docs/concepts/non-standard-charts-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Non-standard charts data: ​ticker.pointfigure()​.

## ​ticker.pointfigure()​

Point and Figure (PnF) charts only plot price movements, without taking time into consideration. A column of X’s is plotted as the price rises, and O’s are plotted when price drops. The [ticker.pointfigure()](https://www.tradingview.com/pine-script-reference/v6/#fun_ticker%7Bdot%7Dpointfigure) function creates a ticker id which can be used with [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request%7Bdot%7Dsecurity) to fetch “PnF” values, but there is no Pine Script function to draw such bars on the chart. Every column of X’s or O’s is represented with four numbers. You may think of them as synthetic OHLC PnF values:

```
//@version=6
indicator("", "", true)
pnfTicker = ticker.pointfigure(syminfo.tickerid, "hl", "ATR", 14, 3)
[pnfO, pnfC] = request.security(pnfTicker, timeframe.period, [open, close], barmerge.gaps_on)
plot(pnfO, "PnF Open", color.green, 4, plot.style_linebr)
plot(pnfC, "PnF Close", color.red, 4, plot.style_linebr)

```

 [

Previous

####   Libraries  ](/pine-script-docs/concepts/libraries) [

Next

####  Other timeframes and data   ](/pine-script-docs/concepts/other-timeframes-and-data)

## On this page[

- Introduction](#introduction)[
- ticker.heikinashi()](#tickerheikinashi)[
- ticker.renko()](#tickerrenko)[
- ticker.linebreak()](#tickerlinebreak)[
- ticker.kagi()](#tickerkagi)[
- ticker.pointfigure()](#tickerpointfigure)
