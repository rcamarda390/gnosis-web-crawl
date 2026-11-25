---
title: "Other timeframes and data: Tuples of intrabar data (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: Tuples of intrabar data (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-32.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-34.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: Tuples of intrabar data (cont. 3).

## Tuples of intrabar data (cont. 3)

Note that:
- The script draws each candle using two [lines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md): one to represent wicks and the other to represent the body. Since the script can display up to 500 lines on the chart, we’ve limited the maxIntrabars input to 250.
- The lowerTimeframe value is the result of calculating the [math.ceil()](https://www.tradingview.com/pine-script-reference/v6/#fun_math.ceil) of the [timeframe.in_seconds()](https://www.tradingview.com/pine-script-reference/v6/#fun_timeframe.in_seconds) divided by the maxIntrabars and converting to a [valid timeframe string](by-subject/pine-script-docs/general/pine-script-docs-concepts-timeframes.md) with [timeframe.from_seconds()](https://www.tradingview.com/pine-script-reference/v6/#fun_timeframe.from_seconds).
- The script sets the top of the box drawing using the [array.max()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.max) of the requested hData array, and it sets the box’s bottom using the [array.min()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.min) of the requested lData array. As we see on the chart, these values correspond to the [high](https://www.tradingview.com/pine-script-reference/v6/#var_high) and [low](https://www.tradingview.com/pine-script-reference/v6/#var_low) of the chart bar.

## Requesting collections

In some cases, a script might need to request [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) from an intrabar context. However, in contrast to [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security), scripts cannot use collection references or calls to functions that return them as the expression argument in a [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf) call, because [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) cannot directly store references to other [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).

Despite these limitations, it is possible to request [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) from lower timeframes, if needed, with the help of wrapper types.

NoticeThe technique described below is advanced and not recommended for beginners, because it requires an understanding of how [user-defined types](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) with [collection](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) fields work. When possible, use simpler methods to manage LTF requests. Use the following technique only if others do not suffice.

To make [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) requestable with [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf), we must create a [UDT](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) with a field to reference a collection ID. This step is necessary since [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) cannot reference other [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) directly but can reference UDTs with collection fields:

```
//@type A "wrapper" type for storing an `array<float>` reference.
type Wrapper
    array<float> collection
```
