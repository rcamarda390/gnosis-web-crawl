---
title: "Other timeframes and data: Calculating financial metrics (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: Calculating financial metrics (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-49.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-51.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: Calculating financial metrics (cont. 2).

## Calculating financial metrics (cont. 2)

Note that:
- Since not all companies publish quarterly financial reports, one may need to change the “FQ” in these functions to match the minimum reporting period for a specific company, as the [request.financial()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.financial) calls will return [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) when “FQ” data isn’t available.

## Financial IDs

Below is an overview of all financial metrics one can request via [request.financial()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.financial), along with the periods in which reports may be available. We’ve divided this information into four tables corresponding to the categories displayed in the “Financials” section of the “Indicators” menu:
- [Income statements](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md)
- [Balance sheet](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md)
- [Cash flow](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md)
- [Statistics](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md)

Each table has the following three columns:
- The first column contains descriptions of each metric with links to Help Center pages for additional information.
- The second column lists the possible period arguments allowed for the metric. Note that all available values may not be compatible with specific ticker IDs, e.g., while “FQ” may be a possible argument, it will not work if the issuing company does not publish quarterly data.
- The third column lists the “string” IDs for the financial_id argument in [request.financial()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.financial).

TipThe tables in these sections are quite lengthy, because there are many financial_id arguments available. Use the “Click to show/hide” option above each table to toggle its visibility.

#### Income statements

This table lists the available metrics that provide information about a company’s income, costs, profits and losses. Click to show/hide

## Financial IDs (cont. 1)

|  Financial |  period |  financial_id |
|  [After tax other income/expense](https://www.tradingview.com/support/solutions/43000563497) |  FQ, FH, FY, TTM |  AFTER_TAX_OTHER_INCOME |
|  [Average basic shares outstanding](https://www.tradingview.com/support/solutions/43000670320) |  FQ, FH, FY |  BASIC_SHARES_OUTSTANDING |
|  [Basic earnings per share (Basic EPS)](https://www.tradingview.com/support/solutions/43000563520) |  FQ, FH, FY, TTM |  EARNINGS_PER_SHARE_BASIC |
|  [Cost of goods sold](https://www.tradingview.com/support/solutions/43000553618) |  FQ, FH, FY, TTM |  COST_OF_GOODS |
|  [Deprecation and amortization](https://www.tradingview.com/support/solutions/43000563477) |  FQ, FH, FY, TTM |  DEP_AMORT_EXP_INCOME_S |
|  [Diluted earnings per share (Diluted EPS)](https://www.tradingview.com/support/solutions/43000553616) |  FQ, FH, FY, TTM |  EARNINGS_PER_SHARE_DILUTED |
|  [Diluted net income available to common stockholders](https://www.tradingview.com/support/solutions/43000563516) |  FQ, FH, FY, TTM |  DILUTED_NET_INCOME |
|  [Diluted shares outstanding](https://www.tradingview.com/support/solutions/43000670322) |  FQ, FH, FY |  DILUTED_SHARES_OUTSTANDING |
|  [Dilution adjustment](https://www.tradingview.com/support/solutions/43000563504) |  FQ, FH, FY, TTM |  DILUTION_ADJUSTMENT |
|  [Discontinued operations](https://www.tradingview.com/support/solutions/43000563502) |  FQ, FH, FY, TTM |  DISCONTINUED_OPERATIONS |
|  [EBIT](https://www.tradingview.com/support/solutions/43000670329) |  FQ, FH, FY, TTM |  EBIT |
|  [EBITDA](https://www.tradingview.com/support/solutions/43000553610) |  FQ, FH, FY, TTM |  EBITDA |
|  [Equity in earnings](https://www.tradingview.com/support/solutions/43000563487) |  FQ, FH, FY, TTM |  EQUITY_IN_EARNINGS |
|  [Gross profit](https://www.tradingview.com/support/solutions/43000553611) |  FQ, FH, FY, TTM |  GROSS_PROFIT |
