---
title: "Other timeframes and data: Requestable data (cont. 20)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: Requestable data (cont. 20)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-27.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-29.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: Requestable data (cont. 20).

## Requestable data (cont. 20)

The script contains a TickerInfo UDT with “string” fields for syminfo.* values, an [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) field to store recent “float” price data, and an “int” field to hold the requested ticker’s [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) value. It assigns a new TickerInfo ID to an info variable on every bar and uses the variable as the expression in [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) to retrieve the ID of an [object](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md) representing the calculated info from the specified symbol.

The script displays the requestedInfo object’s description, tickerType, currency, and barIndex values in a [label](https://www.tradingview.com/pine-script-reference/v6/#type_label) and uses [plotcandle()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotcandle) to display the values from its prices array:

## Requestable data (cont. 21)

```
//@version=6
indicator("Requesting user-defined types demo", "Ticker info")

//@variable The symbol to request information from.
string symbol = input.symbol("NASDAQ:AAPL", "Symbol")

//@type               A custom type containing information about a ticker.
//@field description  The symbol's description.
//@field tickerType   The type of ticker.
//@field currency     The symbol's currency.
//@field prices       An array of the symbol's current prices.
//@field barIndex     The ticker's `bar_index`.
type TickerInfo
    string       description
    string       tickerType
    string       currency
    array<float> prices
    int          barIndex

//@variable A `TickerInfo` object containing current data.
info = TickerInfo.new(
     syminfo.description, syminfo.type, syminfo.currency, array.from(open, high, low, close), bar_index
 )
//@variable The `info` requested from the specified `symbol`.
TickerInfo requestedInfo = request.security(symbol, timeframe.period, info)
// Assign a new `TickerInfo` instance to `requestedInfo` if one wasn't retrieved.
if na(requestedInfo)
    requestedInfo := TickerInfo.new(prices = array.new<float>(4))

//@variable A label displaying information from the `requestedInfo` object.
var infoLabel = label.new(
     na, na, "", color = color.purple, style = label.style_label_left, textcolor = color.white, size = size.large
 )
//@variable The text to display inside the `infoLabel`.
string infoText = na(requestedInfo) ? "" : str.format(
     "{0}\nType: {1}\nCurrency: {2}\nBar Index: {3}",
     requestedInfo.description, requestedInfo.tickerType, requestedInfo.currency, requestedInfo.barIndex
 )

// Set the `point` and `text` of the `infoLabel`.
label.set_point(infoLabel, chart.point.now(array.last(requestedInfo.prices)))
label.set_text(infoLabel, infoText)
// Plot candles using the values from the `prices` array of the `requestedInfo`.
plotcandle(
     requestedInfo.prices.get(0), requestedInfo.prices.get(1), requestedInfo.prices.get(2), requestedInfo.prices.get(3),
     "Requested Prices"
 )
```

## Requestable data (cont. 22)

Note that:
- The syminfo.* variables used in this script all return “simple string” qualified types. However, [objects](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md) in Pine are always qualified as “series”. Consequently, all values assigned to the info object’s fields automatically adopt the “series” [qualifier](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).
- It is possible for the [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call to return [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) due to differences between the data requested from the symbol and the main chart. This script assigns a new TickerInfo object to the requestedInfo in that case to prevent runtime errors.
