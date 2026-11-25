---
title: "Indicators: Can I create an indicator that plots like the built-in Volume or Volume Profile indicators? (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/indicators
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Indicators: Can I create an indicator that plots like the built-in Volume or Volume Profile indicators? (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-indicators.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-indicators-3.md
---

# Indicators

> Source: https://www.tradingview.com/pine-script-docs/faq/indicators · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Indicators: Can I create an indicator that plots like the built-in Volume or Volume Profile indicators? (cont. 3).

## Can I create an indicator that plots like the built-in Volume or Volume Profile indicators? (cont. 3)

```
//@version=6
indicator("Dynamically scaled volume", overlay=true, max_lines_count=500)

// Import the PineCoders' VisibleChart library
import PineCoders/VisibleChart/5 as visibleChart

const float    RELATIVE_HEIGHT    = 0.3 // 30% matches the built-in volume indicator.
const string   BOTTOM_TTIP = ("Copy the bottom margin % from your chart settings to here, and then set the bottom"
  + " margin to *zero* on the chart settings.")

int bottomInput = input.int(title = "Bottom Margin %", defval = 10, minval = 0, maxval = 100, tooltip = BOTTOM_TTIP)

// Get the highest volume, and highest and lowest price points, by calculating on each bar during the visible window.
var float hiVol   = na
var float hiPrice = na
var float loPrice = na
if visibleChart.barIsVisible()
    hiVol   := na(hiVol)   ? volume : math.max(hiVol,   volume)
    hiPrice := na(hiPrice) ? high   : math.max(hiPrice, high)
    loPrice := na(loPrice) ? low    : math.min(loPrice, low)

int bars = visibleChart.bars()
// Calculate the thickness for the lines based on how many bars are displayed.
int lineWidth = math.ceil(1000/bars)

// Draw the lines once, when the visible window ends.
if time == chart.right_visible_bar_time
    // Calculate the bottom y coordinate for all lines once.
    float priceDifference = hiPrice - loPrice
    float scale = (priceDifference / hiVol) * RELATIVE_HEIGHT
    float bottomY = loPrice - (bottomInput / 100) * priceDifference
    // Loop through the visible window using the historical operator.
    for i = bars - 1 to 0
        // Calculate the top y coordinate for each line.
        float topY = bottomY + (volume[i] * scale)
        // Draw the line.
        line.new(x1 = bar_index - i, y1 = bottomY, x2 = bar_index - i, y2 = topY, color = close[i] >= open[i] ?
          color.new(color.green, 50) : color.new(color.red, 50), width = lineWidth)
```

## Can I create an indicator that plots like the built-in Volume or Volume Profile indicators? (cont. 4)

This script has some other limitations:
- The lines do not begin from the bottom of the chart if other indicators display plots or drawings below that level.
- In common with any script that uses the [chart.right_visible_bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_chart.right_visible_bar_time) or [chart.left_visible_bar_time](https://www.tradingview.com/pine-script-reference/v6/#var_chart.left_visible_bar_time) built-in variables, the script must refresh each time the chart is moved or a new bar appears.
- There is a maximum [limit](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md) of 500 lines per script.
- The width of the lines is calculated based on how many bars are visible. However, a Pine script has no way of knowing how much blank space there is to the right of the final bar. If the user scrolls to the right, the lines can appear too wide and overlap each other.
