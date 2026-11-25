---
title: "Techniques: How can my script identify what chart type is active?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/techniques
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Techniques: How can my script identify what chart type is active?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques-4.md
---

# Techniques

> Source: https://www.tradingview.com/pine-script-docs/faq/techniques · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Techniques: How can my script identify what chart type is active?.

## How can my script identify what chart type is active?

Various boolean [built-in](by-subject/pine-script-docs/general/pine-script-docs-language-built-ins.md) variables within the chart.* namespace enable a script to detect the type of chart it is running on.

The following example script defines a function, chartTypeToString(), which uses the chart.* built-ins to identify the chart type and convert this information into a string. It then displays the detected chart type in a table on the chart.

```
//@version=6
indicator("Chart type", "", true)

chartTypeToString() =>
    string result = switch
        chart.is_standard   => "Standard"
        chart.is_heikinashi => "Heikin-Ashi"
        chart.is_kagi       => "Kagi"
        chart.is_linebreak  => "Line Break"
        chart.is_pnf        => "Point and Figure"
        chart.is_range      => "Range"
        chart.is_renko      => "Renko"

if barstate.islastconfirmedhistory
    var table display = table.new(position.bottom_right, 1, 1, bgcolor = chart.fg_color)
    table.cell(display, 0, 0, str.format("Chart type: {0}", chartTypeToString()), text_color = chart.bg_color)
```

## How can I plot the highest and lowest visible candle values?

To plot the highest [high](https://www.tradingview.com/pine-script-reference/v6/#var_high) and lowest [low](https://www.tradingview.com/pine-script-reference/v6/#var_low) within the range of visible bars, a script can use the [chart.left_visible_bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_chart.left_visible_bar_time) and [chart.right_visible_bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_chart.right_visible_bar_time) built-ins. These variables allow the script to identify the times of the earliest and latest visible bars on the chart and calculate the maximum or minimum values within that range.

The [VisibleChart](https://www.tradingview.com/script/j7vCseM2-VisibleChart/) library by [PineCoders](https://www.tradingview.com/u/PineCoders/) offers such functionality with its high() and low() functions, which dynamically calculate the highest and lowest values of the currently visible bars.

The following example script uses functions from this library to create two horizontal [lines](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) on the chart, signifying the highest and lowest price points within the range of visible bars. The script draws [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) for these lines, displaying both the price and the corresponding timestamp for each high and low point. As the chart is manipulated through scrolling or zooming, these lines and labels dynamically update to reflect the highest and lowest values of the newly visible bars:
