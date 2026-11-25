---
title: "Other timeframes and data: ​request.dividends()​, ​request.splits()​, and ​request.earnings()​ (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: ​request.dividends()​, ​request.splits()​, and ​request.earnings()​ (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-44.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-46.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: ​request.dividends()​, ​request.splits()​, and ​request.earnings()​ (cont. 1).

## ​request.dividends()​, ​request.splits()​, and ​request.earnings()​ (cont. 1)

The field parameter determines the data the function will retrieve. Each of these functions accepts different built-in variables as the field argument since each requests different information about a stock:
- The [request.dividends()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.dividends) function retrieves current dividend information for a stock, i.e., the amount per share the issuing company paid out to investors who purchased shares before the ex-dividend date. Passing the built-in [dividends.gross](https://www.tradingview.com/pine-script-reference/v6/#var_dividends.gross) or [dividends.net](https://www.tradingview.com/pine-script-reference/v6/#var_dividends.net) variables to the field parameter specifies whether the returned value represents dividends before or after factoring in expenses the company deducts from its payouts.

## ​request.dividends()​, ​request.splits()​, and ​request.earnings()​ (cont. 2)

- The [request.splits()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.splits) function retrieves current split and reverse split information for a stock. A split occurs when a company increases its outstanding shares to promote liquidity. A reverse split occurs when a company consolidates its shares and offers them at a higher price to attract specific investors or maintain their listing on a market that has a minimum per-share price. Companies express their split information as ratios. For example, a 5:1 split means the company issued additional shares to its shareholders so that they have five times the number of shares they had before the split, and the raw price of each share becomes one-fifth of the previous price. Passing [splits.numerator](https://www.tradingview.com/pine-script-reference/v6/#var_splits.numerator) or [splits.denominator](https://www.tradingview.com/pine-script-reference/v6/#var_splits.denominator) to the field parameter of [request.splits()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.splits) determines whether it returns the numerator or denominator of the split ratio.

## ​request.dividends()​, ​request.splits()​, and ​request.earnings()​ (cont. 3)

- The [request.earnings()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.earnings) function retrieves the earnings per share (EPS) information for a stock ticker’s issuing company. The EPS value is the ratio of a company’s net income to the number of outstanding stock shares, which investors consider an indicator of the company’s profitability. Passing [earnings.actual](https://www.tradingview.com/pine-script-reference/v6/#var_earnings.actual), [earnings.estimate](https://www.tradingview.com/pine-script-reference/v6/#var_earnings.estimate), or [earnings.standardized](https://www.tradingview.com/pine-script-reference/v6/#var_earnings.standardized) as the field argument in [request.earnings()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.earnings) respectively determines whether the function requests the actual, estimated, or standardized EPS value.

For a detailed explanation of the gaps, lookahead, and ignore_invalid_symbol parameters of these functions, see the [Common characteristics](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) section at the top of this page.

It’s important to note that the values returned by these functions reflect the data available as it comes in. This behavior differs from financial data originating from a [request.financial()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.financial) call in that the underlying data from such calls becomes available according to a company’s fiscal reporting period.

TipScripts can also retrieve information about upcoming earnings and dividends for an instrument via the earnings.future_* and dividends.future_* built-in variables.
