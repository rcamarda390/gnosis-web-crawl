---
title: "Other timeframes and data: Requesting collections (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: Requesting collections (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-34.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-36.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: Requesting collections (cont. 3).

## Requesting collections (cont. 3)

```
//@version=6
indicator("Requesting LTF collections demo", "Intrabar viewer", true)

//@variable The timeframe of the LTF data request.
string lowerTimeframe = input.timeframe("1", "Timeframe")
//@variable The index of the intrabar to show on each chart bar. 0 is the first available intrabar.
int intrabarIndex = input.int(0, "Intrabar to show", 0)

//@variable A custom type to store an `array<float>` reference.
type Prices
    array<float> data

//@function Returns the ID of a new `Prices` instance containing current `open`, `high`, `low`, and `close` prices.
newPrices() =>
    Prices.new(array.from(open, high, low, close))

//@variable An array of `Prices` IDs requested from the `lowerTimeframe`.
array<Prices> requestedPrices = request.security_lower_tf(syminfo.tickerid, lowerTimeframe, newPrices())

//@variable The `Prices` ID from the `requestedPrices` array at the `intrabarIndex`, or `na` if not available.
Prices intrabarPrices = array.size(requestedPrices) > intrabarIndex ? array.get(requestedPrices, intrabarIndex) : na
//@variable The `data` array ID from the `intrabarPrices` object, or the ID of an array of `na` values if `intrabarPrices` is `na`.
array<float> intrabarData = na(intrabarPrices) ? array.new<float>(4, na) : intrabarPrices.data

// Plot the `intrabarData` values as candles.
plotcandle(intrabarData.get(0), intrabarData.get(1), intrabarData.get(2), intrabarData.get(3))
```

## Requesting collections (cont. 4)

Note that:
- The intrabarPrices variable references a Prices object only if the size of the requestedPrices array is greater than the intrabarIndex, because attempting to use [array.get()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.get) to retrieve an element that doesn’t exist causes an [out of bounds error](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md).
- The intrabarData variable references an array from the intrabarPrices.data field only if the intrabarPrices variable references a Prices object. If intrabarPrices holds [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) because intrabar data is not available for a bar, the intrabarData variable references an array of [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values.
- The process used in this example is not necessary to achieve the intended result. Instead of using [UDTs](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), we can use the tuple [open, high, low, close] as the expression argument in the request to retrieve a tuple of [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) for further operations. See the [Tuples of intrabar data](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) section above for more information.
