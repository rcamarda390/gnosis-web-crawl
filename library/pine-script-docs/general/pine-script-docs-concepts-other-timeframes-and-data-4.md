---
title: "Other timeframes and data: ​gaps​ (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: ​gaps​ (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-5.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: ​gaps​ (cont. 2).

## ​gaps​ (cont. 2)

Note that:
- [barmerge.gaps_off](https://www.tradingview.com/pine-script-reference/v6/#var_barmerge.gaps_off) is the default value for the gaps parameter in all applicable request.*() functions.
- The script plots the requested series as lines with breaks ([plot.style_linebr](https://www.tradingview.com/pine-script-reference/v6/#var_plot.style_linebr)), which do not bridge over [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values as the default style ([plot.style_line](https://www.tradingview.com/pine-script-reference/v6/#var_plot.style_line)) does.
- When using [barmerge.gaps_off](https://www.tradingview.com/pine-script-reference/v6/#var_barmerge.gaps_off), the [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) function returns the last confirmed [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) from the hourly timeframe on all historical bars. When running on realtime bars (the bars with the [color.aqua](https://www.tradingview.com/pine-script-reference/v6/#var_color.aqua) background in this example), it returns the symbol’s current [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) value, regardless of confirmation. For more information, see the [Historical and realtime behavior](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) section of this page.

## ​ignore_invalid_symbol​

The ignore_invalid_symbol parameter of request.*() functions determines how a function handles invalid data requests, e.g.:
- Using a request.*() function with a nonexistent ticker ID as the symbol/ticker parameter.
- Using [request.financial()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.financial) to retrieve information that does not exist for the specified symbol or period.
- Using [request.economic()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.economic) to request a field that does not exist for a country_code.

A request.*() function call produces a runtime error and halts the execution of the script when making an erroneous request if its ignore_invalid_symbol parameter is false. When this parameter’s value is true, the function returns [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values in such a case instead of raising an error.

This example uses request.*() calls within a [user-defined function](by-subject/pine-script-docs/general/pine-script-docs-language-user-defined-functions.md) to retrieve data for estimating an instrument’s market capitalization (market cap). The user-defined calcMarketCap() function calls [request.financial()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.financial) to retrieve the total shares outstanding for a symbol and [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) to retrieve a tuple containing the symbol’s [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) and [syminfo.currency](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.currency) values. We’ve included ignore_invalid_symbol = true in both of these request.*() calls to prevent runtime errors for invalid requests.

## ​ignore_invalid_symbol​ (cont. 1)

The script displays a [formatted string](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) representing the symbol’s estimated market cap value and currency in a [table](https://www.tradingview.com/pine-script-reference/v6/#type_table) on the chart and uses a [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) call to visualize the marketCap history:
