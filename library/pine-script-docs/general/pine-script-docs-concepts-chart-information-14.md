---
title: "Chart information: Symbol information (cont. 9)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/chart-information
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Chart information: Symbol information (cont. 9)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-13.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-15.md
---

# Chart information

> Source: https://www.tradingview.com/pine-script-docs/concepts/chart-information · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Chart information: Symbol information (cont. 9).

## Symbol information (cont. 9)

```
//@version=6
indicator("`syminfo.*` variables demo", overlay = true, behind_chart = false)

if barstate.isfirst
    //@variable References a `table` object that displays symbol and instrument information on the chart.
    table displayTable = table.new(position.middle_right, 2, 9, border_color = chart.fg_color, border_width = 1)
    //@variable References an array of "string" titles for the table's first column.
    array<string> titles = array.from(
        "Ticker ID", "Symbol", "Prefix", "Type", "Description", "ISIN",
        "Currency", "Tick size", "Point value"
    )
    //@variable References an array of "string" representations of `syminfo.*` values for the second column.
    array<string> values = array.from(
        syminfo.tickerid, syminfo.ticker, syminfo.prefix, syminfo.type, syminfo.description, syminfo.isin,
        syminfo.currency, str.tostring(syminfo.mintick), str.tostring(syminfo.pointvalue)
    )
    // Loop through the arrays and populate the rows with the corresponding `titles` and `values` elements.
    for i = 0 to 8
        displayTable.cell(0, i, titles.get(i), text_color = chart.fg_color)
        displayTable.cell(1, i, values.get(i), text_color = chart.fg_color)

```

Note that:
- The script initializes and populates the table only on the first bar because the values of the syminfo.* variables used in the code do not change from bar to bar. After the script creates the table and sets its cells on the first bar, the table’s output persists on the right side of the chart.
- The script uses the [chart.fg_color](https://www.tradingview.com/pine-script-reference/v6/#var_chart.fg_color) variable to set the color of the table’s borders and text. The variable’s value changes based on the color of the chart’s background. See the [Chart type and color](by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information.md) section below for more information.

## Time series information

Two built-in variables store information about the bar indices in the [time series](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) for the current chart, or for a requested dataset if used in the expression argument of a request.*() function call:
- [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index): Stores a “series int” value representing the time series index for the current bar. The value is 0 on the first available bar, 1 on the second bar, and so on. The value on the last available bar is one less than the total number of bars.
- [last_bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_last_bar_index): Stores a “series int” value representing the time series index of the last available bar. The value is consistently one less than the total number of available bars, even while the script executes on the first bar.
