---
title: "Other timeframes and data: ​request.currency_rate()​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: ​request.currency_rate()​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-42.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-44.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: ​request.currency_rate()​.

## ​request.currency_rate()​

When a script needs to convert values expressed in one currency to another, one can use [request.currency_rate()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.currency_rate). This function requests a daily rate for currency conversion calculations based on currency pair or [spread](https://www.tradingview.com/support/solutions/43000502298/) data from the most popular exchanges, providing a simpler alternative to fetching specific pairs or [spreads](https://www.tradingview.com/support/solutions/43000502298/) with [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security).

While one can use [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) to retrieve daily currency rates, its use case is more involved than [request.currency_rate()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.currency_rate), as one needs to supply a valid ticker ID for a currency pair or spread to request the rate. Additionally, a historical offset and [barmerge.lookahead_on](https://www.tradingview.com/pine-script-reference/v6/#var_barmerge.lookahead_on) are necessary to prevent the results from repainting, as explained in [this section](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md).

The [request.currency_rate()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.currency_rate) function, on the other hand, only requires currency codes. No ticker ID is needed when requesting rates with this function, and it ensures non-repainting results without requiring additional specification.

The function’s signature is as follows:

```

request.currency_rate(from, to, ignore_invalid_currency) → series float
```

## ​request.currency_rate()​ (cont. 1)

The from parameter specifies the currency to convert, and the to parameter specifies the target currency. Both parameters accept “string” values representing valid currency codes (e.g., “USD”) or any built-in currency.* variable (e.g., [currency.USD](https://www.tradingview.com/pine-script-reference/v6/#var_currency.USD)).

When the function cannot calculate a valid conversion rate between the specified from and to currencies, programmers can decide whether it raises a runtime error or returns [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) via the ignore_invalid_currency parameter. The default value is false, meaning the function raises a runtime error and halts the script’s executions.

The following example demonstrates a simple use case for [request.currency_rate()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.currency_rate). Suppose we want to convert values expressed in Turkish lira ([currency.TRY](https://www.tradingview.com/pine-script-reference/v6/#var_currency.TRY)) to South Korean won ([currency.KRW](https://www.tradingview.com/pine-script-reference/v6/#var_currency.KRW)) using a daily conversion rate. If we use [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) to retrieve the rate, we must supply a valid ticker ID and request the last confirmed [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) from the previous day.
