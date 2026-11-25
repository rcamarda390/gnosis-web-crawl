---
title: "Indicators: Can I use a Pine script with the TradingView screener?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/indicators
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Indicators: Can I use a Pine script with the TradingView screener?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-indicators.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-indicators-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-indicators-4.md
---

# Indicators

> Source: https://www.tradingview.com/pine-script-docs/faq/indicators · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Indicators: Can I use a Pine script with the TradingView screener?.

## Can I use a Pine script with the TradingView screener?

The TradingView [screener](https://www.tradingview.com/screener/) uses only its built-in filters, and cannot use a Pine script. However, the [Pine Screener](https://www.tradingview.com/pine-screener/) can use any Pine script containing [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) or [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition) calls to scan and filter symbols. Add a personal, built-in, or community indicator to your favorites to use it in the Pine Screener. See [this Help Center article](https://www.tradingview.com/support/solutions/43000742436-tradingview-pine-screener-key-features-and-requirements/) for more information.

Alternatively, [search for “screener”](https://www.tradingview.com/scripts/search/screener/) in the Community Collection to find scripts that use the [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) function to screen pre-set lists of symbols.

See also [this FAQ entry](by-subject/pine-script-docs/general/pine-script-docs-faq-alerts.md) for an example script that generates alerts on multiple symbols.

## How can I use the output from one script as input to another?

Scripts with an input of type [input.source()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.source) can take a plot from another script (up to a maximum of ten) as an input. Select the script and plot to take as input in the script’s “Settings” tab. If the user removes the script from the chart and adds it again, they must select the correct inputs again.

The sources used as external inputs must originate from indicators; they cannot originate from strategies. However, plots originating from indicators can be used in strategies.

For further information, refer to [this blog post](https://www.tradingview.com/blog/en/more-external-inputs-for-scripts-38014/) and the [Source input section](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) in the User Manual.

## Can my script draw on the main chart when it’s running in a separate pane?

Scripts that have the overlay parameter in the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) or [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) functions set to false appear in a separate pane to the main chart. Such scripts can affect the display of the main chart in only two ways:
- Changing bar colors, using the [barcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_barcolor) function.
- Forcing plots to overlay, using force_overlay = true in the plotting function. The force_overlay parameter is available in most functions that draw on the chart.
