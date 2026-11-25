---
title: "Other timeframes and data: Data feeds (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: Data feeds (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-14.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-16.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: Data feeds (cont. 1).

## Data feeds (cont. 1)

These points may account for variations in the values retrieved by request.*() functions when requesting data from other contexts. They may also result in discrepancies between data received on realtime bars and historical bars. There are no steadfast rules about the variations one may encounter in their requested data feeds.

NoteAs a rule, TradingView does not generate data; it relies on its data providers for the information displayed on charts and accessed by scripts.

When using data feeds requested from other contexts, it’s also crucial to consider the time axis differences between the chart the script executes on and the requested feeds since request.*() functions adapt the returned series to the chart’s time axis. For example, requesting “BTCUSD” data on the “SPY” chart with [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) will only show new values when the “SPY” chart has new data as well. Since “SPY” is not a 24-hour symbol, the “BTCUSD” data returned will contain gaps that are otherwise not present when viewing its chart directly.

## ​request.security()​

The [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) function allows scripts to request data from other contexts than the chart the script executes on, such as:
- Other symbols, including [spread symbols](https://www.tradingview.com/support/solutions/43000502298/)
- Other timeframes (see our User Manual’s page on [Timeframes](by-subject/pine-script-docs/general/pine-script-docs-concepts-timeframes.md) to learn about timeframe specifications in Pine Script)
- [Custom contexts](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md), including alternative sessions, price adjustments, chart types, etc. using ticker.*() functions

This is the function’s signature:

```

request.security(symbol, timeframe, expression, gaps, lookahead, ignore_invalid_symbol, currency, calc_bars_count) → series <type>
```

## ​request.security()​ (cont. 1)

The symbol value is the ticker identifier representing the symbol to fetch data from. This parameter accepts values in any of the following formats:
- A “string” representing a symbol (e.g., “IBM” or “EURUSD”) or an “Exchange:Symbol” pair (e.g., “NYSE:IBM” or “OANDA:EURUSD”). When the value does not contain an exchange prefix, the function selects the exchange automatically. We recommend specifying the exchange prefix when possible for consistent results. Users can also pass an empty string to this parameter, which prompts the function to use the current chart’s symbol.
- A “string” representing a [spread symbol](https://www.tradingview.com/support/solutions/43000502298/) (e.g., “AMD/INTC”). Note that “Bar Replay” mode does not work with these symbols.
- The [syminfo.ticker](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.ticker) or [syminfo.tickerid](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.tickerid) built-in variables, which return the symbol or the “Exchange:Symbol” pair that the current chart references. We recommend using [syminfo.tickerid](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.tickerid) to avoid ambiguity unless the exchange information does not matter in the data request. For more information on syminfo.* variables, see [this](by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information.md) section of our [Chart information](by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information.md) page.
- A custom ticker identifier created using ticker.*() functions. Ticker IDs constructed from these functions may contain additional settings for requesting data using [non-standard chart](by-subject/pine-script-docs/general/pine-script-docs-concepts-non-standard-charts-data.md) calculations, alternative sessions, and other contexts. See the [Custom contexts](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) section for more information.
