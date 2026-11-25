---
title: "Other timeframes and data"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-2.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data.

## Introduction

Pine Script® allows users to request data from sources and contexts other than those their charts use. The functions we present on this page can fetch data from a variety of alternative sources:
- [request.security()](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) retrieves data from another symbol, timeframe, or other context.
- [request.security_lower_tf()](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) retrieves intrabar data, i.e., data from a timeframe lower than the chart timeframe.
- [request.currency_rate()](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) requests a daily rate to convert a value expressed in one currency to another.
- [request.dividends(), request.splits(), and request.earnings()](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) respectively retrieve information about an issuing company’s dividends, splits, and earnings.
- [request.financial()](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) retrieves financial data from [FactSet](https://www.factset.com/).
- [request.economic()](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) retrieves economic and industry data.
- [request.footprint()](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) retrieves volume footprint data.
- [request.seed()](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) retrieves data from a user-maintained GitHub repository.

NoteThroughout this page, and in other parts of our documentation that discuss request.*() functions, we often use the term “context” to describe the symbol, timeframe, and any modifications – such as price adjustments, session settings, and non-standard chart types – that apply to a chart or the data retrieved by a script.

These are the signatures of the functions in the request.* namespace:

## Introduction (cont. 1)

```

request.security(symbol, timeframe, expression, gaps, lookahead, ignore_invalid_symbol, currency, calc_bars_count) → series <type>

request.security_lower_tf(symbol, timeframe, expression, ignore_invalid_symbol, currency, ignore_invalid_timeframe, calc_bars_count) → array<type>

request.currency_rate(from, to, ignore_invalid_currency) → series float

request.dividends(ticker, field, gaps, lookahead, ignore_invalid_symbol, currency) → series float

request.splits(ticker, field, gaps, lookahead, ignore_invalid_symbol) → series float

request.earnings(ticker, field, gaps, lookahead, ignore_invalid_symbol, currency) → series float

request.financial(symbol, financial_id, period, gaps, ignore_invalid_symbol, currency) → series float

request.economic(country_code, field, gaps, ignore_invalid_symbol) → series float

request.footprint(ticks_per_row, va_percent, imbalance_percent) → series footprint

request.seed(source, symbol, expression, ignore_invalid_symbol, calc_bars_count) → series <type>
```

The request.*() family of functions has numerous potential applications. Throughout this page, we discuss in detail these functions and some of their typical use cases.

TipProgrammers can also enable compatible scripts to perform calculations on data from another timeframe, without requiring request.*() calls, by supplying an argument to the timeframe parameter of the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) declaration statement.

## Common characteristics

Many functions in the request.*() namespace share some common properties and parameters. Before we explore each function in depth, let’s familiarize ourselves with these characteristics.
