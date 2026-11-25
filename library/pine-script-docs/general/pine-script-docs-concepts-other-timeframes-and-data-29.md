---
title: "Other timeframes and data: ​request.security_lower_tf()​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: ​request.security_lower_tf()​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-28.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-30.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: ​request.security_lower_tf()​.

## ​request.security_lower_tf()​

The [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf) function is an alternative to [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) designed for reliably requesting information from lower-timeframe (LTF) contexts.

While [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) can retrieve data from a single intrabar (LTF bar) in each chart bar, [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf) retrieves data from all available intrabars in each chart bar, which the script can access and use in additional calculations. Each [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf) call can retrieve up to 200,000 intrabars from a lower timeframe, depending on the user’s [plan](https://www.tradingview.com/pricing/). See [this](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md) section of our [Limitations](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md) page for more information.

TipWorking with the [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf) function involves frequent usage of arrays, because the function always returns array results. Therefore, we recommend reading the [Arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) page to make the most of this function and understand how to use its returned data.

Below is the function’s signature, which is similar to the signature of [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security):

```

request.security_lower_tf(symbol, timeframe, expression, ignore_invalid_symbol, currency, ignore_invalid_timeframe, calc_bars_count) → array<type>
```

## ​request.security_lower_tf()​ (cont. 1)

This function requests data only from timeframes that are lower than or equal to the chart’s timeframe ([timeframe.period](https://www.tradingview.com/pine-script-reference/v6/#var_timeframe.period)). If the timeframe argument of the [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf) call represents a higher timeframe, the function raises a runtime error or returns [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) results, depending on the ignore_invalid_timeframe parameter. The parameter’s default value is false, meaning the function raises an error and halts the script’s executions if the timeframe argument is invalid.

## Requesting intrabar data

Intrabar data can provide a script with additional information that may not be obvious or accessible from solely analyzing data sampled on the chart’s timerframe. The [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf) function can retrieve many data types from an intrabar context.

Before you venture further in this section, we recommend exploring the [Requestable data](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) portion of the [request.security()](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) section above, which provides foundational information about the types of data one can request. The expression parameter in [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf) accepts most of the same arguments discussed in that section, excluding direct references to [collections](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) and mutable variables. Although it accepts many of the same types of arguments, this function returns [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) results, which comes with some differences in interpretation and handling, as explained below.
