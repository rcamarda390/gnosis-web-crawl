---
title: "Other timeframes and data: ​request.seed()​ (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: ​request.seed()​ (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-79.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: ​request.seed()​ (cont. 2).

## ​request.seed()​ (cont. 2)

```
//@version=6
indicator("Pine Seeds demo", format=format.volume)

//@variable The total positive sentiment for BTC extracted from the "seed_crypto_santiment" repository.
float positiveTotal = request.seed("seed_crypto_santiment", "BTC_SENTIMENT_POSITIVE_TOTAL", close)
//@variable The total negative sentiment for BTC extracted from the "seed_crypto_santiment" repository.
float negativeTotal = request.seed("seed_crypto_santiment", "BTC_SENTIMENT_NEGATIVE_TOTAL", close)

// Plot the data.
plot(positiveTotal, "Positive sentiment", color.teal, 2, plot.style_stepline)
plot(negativeTotal, "Negative sentiment", color.maroon, 2, plot.style_stepline)
```

Note that:
- This example requests data from the repository highlighted in the [Pine Seeds documentation](https://github.com/tradingview-pine-seeds/docs/blob/main/README.md). It exists solely for example purposes, and its data does not update on a regular basis.
- Unlike most other request.*() functions, [request.seed()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.seed) does not have a gaps parameter. It always returns [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values when no new data exists.
- Pine Seeds data is searchable from the chart’s symbol search bar. To load a data feed on the chart, enter the “Repo:File” pair, similar to searching for an “Exchange:Symbol” pair.

[

Previous

#### Non-standard charts data](/pine-script-docs/concepts/non-standard-charts-data)[

Next

#### Repainting](/pine-script-docs/concepts/repainting)

## On this page[

- Introduction](#introduction)[
- Common characteristics](#common-characteristics)[
- Behavior](#behavior)[
- gaps](#gaps)[
- ignore_invalid_symbol](#ignore_invalid_symbol)[
- currency](#currency)[
- lookahead](#lookahead)[
- Dynamic requests](#dynamic-requests)[
- ​“series” arguments](#series-arguments)[
- In local scopes](#in-local-scopes)[
- In libraries](#in-libraries)[
- Nested requests](#nested-requests)[
- Data feeds](#data-feeds)[
- request.security()](#requestsecurity)[
- Timeframes](#timeframes)[
- Higher timeframes](#higher-timeframes)[
- Lower timeframes](#lower-timeframes)[
- Requestable data](#requestable-data)[
- Built-in variables and functions](#built-in-variables-and-functions)[
- Declared variables](#declared-variables)[
- Tuples](#tuples)[
- User-defined functions](#user-defined-functions)[
- Chart points](#chart-points)[
- Collections](#collections)[
- User-defined types](#user-defined-types)[
- request.security_lower_tf()](#requestsecurity_lower_tf)[
- Requesting intrabar data](#requesting-intrabar-data)[
- Intrabar data arrays](#intrabar-data-arrays)[
- Tuples of intrabar data](#tuples-of-intrabar-data)[
- Requesting collections](#requesting-collections)[
- Custom contexts](#custom-contexts)[
- Historical and realtime behavior](#historical-and-realtime-behavior)[
- Avoiding repainting](#avoiding-repainting)[
- Higher-timeframe data](#higher-timeframe-data)[
- Lower-timeframe data](#lower-timeframe-data)[
- request.currency_rate()](#requestcurrency_rate)[
- request.dividends(), request.splits(), and request.earnings()](#requestdividends-requestsplits-and-requestearnings)[
- request.financial()](#requestfinancial)[
- Calculating financial metrics](#calculating-financial-metrics)[
- Financial IDs](#financial-ids)[
- Income statements](#income-statements)[
- Balance sheet](#balance-sheet)[
- Cash flow](#cash-flow)[
- Statistics](#statistics)[
- request.economic()](#requesteconomic)[
- Country/region codes](#countryregion-codes)[

## On this page[ (cont. 1)

- Field codes](#field-codes)[
- request.footprint()](#requestfootprint)[
- Requesting footprints on other datasets](#requesting-footprints-on-other-datasets)[
- request.seed()](#requestseed)
