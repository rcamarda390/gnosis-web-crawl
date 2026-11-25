---
title: "Other timeframes and data: ​request.economic()​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: ​request.economic()​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-58.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-60.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: ​request.economic()​.

## ​request.economic()​

The [request.economic()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.economic) function provides scripts with the ability to retrieve economic data for a specified country or region, including information about the state of the economy (GDP, inflation rate, etc.) or of a particular industry (steel production, ICU beds, etc.).

Below is the signature for this function:

```

request.economic(country_code, field, gaps, ignore_invalid_symbol) → series float
```

The country_code parameter accepts a “string” value representing the identifier of the country or region to request economic data for (e.g., “US”, “EU”, etc.). See the [Country/region codes](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) section for a complete list of codes this function supports. Note that the economic metrics available depend on the country or region specified in the function call.

The field parameter accepts a “string” specifying the metric that the function requests. The [Field codes](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) section covers all accessible metrics and the countries/regions they’re available for.

For a detailed explanation on the last two parameters of this function, see the [Common characteristics](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) section at the top of this page.

This simple example requests the growth rate of the Gross Domestic Product (“GDPQQ”) for the United States (“US”) using [request.economic()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.economic), then [plots](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md) its value on the chart with a [gradient color](https://www.tradingview.com/pine-script-docs/concepts/concepts/colors/#colorfrom_gradient):

## ​request.economic()​ (cont. 1)

```
//@version=6
indicator("Requesting economic data demo")

//@variable The GDP growth rate for the US economy.
float gdpqq = request.economic("US", "GDPQQ")

//@variable The all-time maximum growth rate.
float maxRate = ta.max(gdpqq)
//@variable The all-time minimum growth rate.
float minRate = ta.min(gdpqq)

//@variable The color of the `gdpqq` plot.
color rateColor = switch
    gdpqq >= 0 => color.from_gradient(gdpqq, 0, maxRate, color.purple, color.blue)
    =>            color.from_gradient(gdpqq, minRate, 0, color.red, color.purple)

// Plot the results.
plot(gdpqq, "US GDP Growth Rate", rateColor, style = plot.style_area)
```

Note that:
- This example does not include a gaps argument in the [request.economic()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.economic) call, so the function uses the default [barmerge.gaps_off](https://www.tradingview.com/pine-script-reference/v6/#var_barmerge.gaps_off). In other words, it returns the last retrieved value when new data isn’t yet available.

TipThe tables in the sections below are rather large, because there are numerous country_code and field arguments available. Use the “Click to show/hide” option above each table to toggle its visibility.

## Country/region codes

The table in this section lists all country/region codes available for use with [request.economic()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.economic). The first column of the table contains the “string” values that represent the country or region code, and the second column contains the corresponding country/region names.

It’s important to note that the value used as the country_code argument determines which [field codes](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) are accessible to the function. Click to show/hide
