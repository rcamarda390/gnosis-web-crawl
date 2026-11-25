---
title: "Other timeframes and data: ​request.seed()​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: ​request.seed()​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-78.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-80.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: ​request.seed()​.

## ​request.seed()​

TradingView aggregates a vast amount of data from its many providers, including price and volume information on tradable instruments, financials, economic data, and more, which users can retrieve in Pine Script using the functions discussed in the sections above, as well as multiple built-in variables.

To further expand the horizons of possible data one can analyze on TradingView, we have [Pine Seeds](https://github.com/tradingview-pine-seeds/docs), which allows users to supply custom user-maintained EOD data feeds via GitHub for use on TradingView charts and within Pine Script code.

NoticeThe creation of new Pine Seeds repositories is currently unavailable. However, the data feeds from existing repositories are still accessible to charts and scripts. The [Pine Seeds documentation](https://github.com/tradingview-pine-seeds/docs/blob/main/README.md) on GitHub provides in-depth information about Pine Seeds functionality and instructions for requesting the return of full Pine Seeds support.

To retrieve data from a Pine Seeds data feed within a script, use the [request.seed()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.seed) function. Below is the function’s signature:

```

request.seed(source, symbol, expression, ignore_invalid_symbol, calc_bars_count) → series <type>
```

The source parameter specifies the unique name of the user-maintained GitHub repository that contains the data feed.

The symbol parameter represents the file name from the “data/” directory of the source repository, excluding the “.csv” file extension. See [this page](https://github.com/tradingview-pine-seeds/docs/blob/main/data.md) for information about the structure of the data stored in repositories.

## ​request.seed()​ (cont. 1)

The expression parameter is the series to evaluate using data extracted from the requested context. It is similar to the equivalent in [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) and [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf). Data feeds stored in user-maintained repos contain [time](https://www.tradingview.com/pine-script-reference/v6/#var_time), [open](https://www.tradingview.com/pine-script-reference/v6/#var_open), [high](https://www.tradingview.com/pine-script-reference/v6/#var_high), [low](https://www.tradingview.com/pine-script-reference/v6/#var_low), [close](https://www.tradingview.com/pine-script-reference/v6/#var_close), and [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume) information, meaning the expression argument can use the corresponding built-in variables, including variables derived from them (e.g., [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index), [ohlc4](https://www.tradingview.com/pine-script-reference/v6/#var_ohlc4), etc.) to request their values from the context of the custom data.

The script below visualizes sample data from the [seed_crypto_santiment](https://github.com/tradingview-pine-seeds/seed_crypto_santiment) demo repository. It uses two calls to [request.seed()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.seed) to retrieve the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) values from the repository’s [BTC_SENTIMENT_POSITIVE_TOTAL](https://github.com/tradingview-pine-seeds/seed_crypto_santiment/blob/master/data/BTC_SENTIMENT_POSITIVE_TOTAL.csv) and [BTC_SENTIMENT_NEGATIVE_TOTAL](https://github.com/tradingview-pine-seeds/seed_crypto_santiment/blob/master/data/BTC_SENTIMENT_NEGATIVE_TOTAL.csv) data feeds and [plots](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md) the results on the chart as step lines:
