---
title: "Other timeframes and data: ​request.dividends()​, ​request.splits()​, and ​request.earnings()​ (cont. 6)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: ​request.dividends()​, ​request.splits()​, and ​request.earnings()​ (cont. 6)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-46.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-48.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: ​request.dividends()​, ​request.splits()​, and ​request.earnings()​ (cont. 6).

## ​request.dividends()​, ​request.splits()​, and ​request.earnings()​ (cont. 6)

Note that:
- We’ve included [barmerge.gaps_on](https://www.tradingview.com/pine-script-reference/v6/#var_barmerge.gaps_on) in the request.*() calls, so they only return values when new data is available. Otherwise, they return [na](https://www.tradingview.com/pine-script-reference/v6/#var_na).
- The script assigns a [table](https://www.tradingview.com/pine-script-reference/v6/#type_table) ID to the infoTable variable on the first chart bar. On subsequent bars, it updates necessary cells with new information whenever data is available.
- If no information is available from any of the request.*() calls throughout the chart’s history (e.g., if the ticker has no dividend information), the script does not initialize the corresponding cells since it’s unnecessary.

## ​request.financial()​

Financial metrics provide investors with insights about a company’s economic and financial health that are not tangible from solely analyzing its stock prices. TradingView offers a wide variety of financial metrics from [FactSet](https://www.factset.com/) that traders can access via the “Financials” tab in the “Indicators” menu of the chart. Scripts can access available metrics for an instrument directly via the [request.financial()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.financial) function.

This is the function’s signature:

```

request.financial(symbol, financial_id, period, gaps, ignore_invalid_symbol, currency) → series float
```

As with the first parameter in [request.dividends()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.dividends), [request.splits()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.splits), and [request.earnings()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.earnings), the symbol parameter in [request.financial()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.financial) requires an “Exchange:Symbol” pair. To request financial information for the chart’s ticker ID, use [syminfo.tickerid](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.tickerid), as [syminfo.ticker](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.ticker) will not work.

The financial_id parameter accepts a “string” value representing the ID of the requested financial metric. TradingView has numerous financial metrics to choose from. See the [Financial IDs](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) section below for an overview of all accessible metrics and their “string” identifiers.
