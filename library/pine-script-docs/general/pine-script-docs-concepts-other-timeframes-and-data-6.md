---
title: "Other timeframes and data: ​currency​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: ​currency​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-7.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: ​currency​.

## ​currency​

The currency parameter of a request.*() function enables programmers to specify the currency of the requested data. If this parameter’s value differs from the symbol’s [syminfo.currency](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.currency) value, the function converts the requested values to express them in the specified currency. The currency parameter accepts a built-in constant from the currency.* namespace, such as [currency.JPY](https://www.tradingview.com/pine-script-reference/v6/#var_currency.JPY), or a string representing a valid currency code (e.g., “JPY”). By default, this parameter accepts a “series” argument that can change across executions. However, if [dynamic requests](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) are not enabled, it accepts only a value with the “simple” [qualifier](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) or a weaker one.

The conversion rate between the [syminfo.currency](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.currency) of the requested data and the specified currency depends on the previous daily value of the corresponding currency pair from the most popular exchange. If no exchange provides the rate directly, the function derives the rate using a [spread symbol](https://www.tradingview.com/support/solutions/43000502298/).

NoteNot all request.*() function calls return values expressed as a currency amount. Therefore, currency conversion is not always necessary. For example, some of the series that the [request.financial()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.financial) function can retrieve – such as the “PIOTROSKI_F_SCORE” and “NUMBER_OF_EMPLOYEES” metrics – use units other than currency. It is up to programmers to determine when currency conversion is appropriate for their data requests.

## ​lookahead​

The lookahead parameter in [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security), [request.dividends()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.dividends), [request.splits()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.splits), and [request.earnings()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.earnings) specifies the lookahead behavior of the function call. Its default value is [barmerge.lookahead_off](https://www.tradingview.com/pine-script-reference/v6/#var_barmerge.lookahead_off).

When requesting data from a higher-timeframe (HTF) context, the lookahead value determines whether the request.*() function can return values from times beyond those of the historical bars it executes on. In other words, the lookahead paremeter determines whether the requested data may contain lookahead bias on historical bars.

When requesting data from a lower-timeframe (LTF) context, the lookahead parameter determines whether the function requests values from the first or last intrabar (LTF bar) of each chart-timeframe bar.

Programmers should exercise extreme caution when using lookahead in their requests, especially when requesting data from higher timeframes. When using [barmerge.lookahead_on](https://www.tradingview.com/pine-script-reference/v6/#var_barmerge.lookahead_on) as the lookahead value, ensure that it does not compromise the integrity of the script’s logic by leaking future data into historical chart bars.
