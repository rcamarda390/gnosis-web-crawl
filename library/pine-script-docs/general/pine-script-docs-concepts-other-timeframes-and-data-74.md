---
title: "Other timeframes and data: ​request.footprint()​ (cont. 7)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: ​request.footprint()​ (cont. 7)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-73.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-75.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: ​request.footprint()​ (cont. 7).

## ​request.footprint()​ (cont. 7)

```
//@version=6
indicator("Retrieving footprint row data demo", max_boxes_count = 500)

//@variable The size of each footprint row, expressed in ticks.
int numTicksInput = input.int(100, "Ticks per footprint row", 1)
//@variable The percentage difference in opposing volume between rows for detecting volume imbalances.
int imbalanceInput = input.int(300, "Imbalance percentage", 1)

//@variable References a `footprint` object for the current bar, or holds `na` if no footprint data is available.
footprint reqFootprint = request.footprint(numTicksInput, imbalance_percent = imbalanceInput)

// Declare a tuple of variables to hold the values returned by the `if` structure for plotting.
// The values are not `na` only if the bar is visible and the `reqFootprint` variable does not hold `na`.
[pocHigh, pocLow, vaHigh, vaLow] = if (
    time >= chart.left_visible_bar_time and time <= chart.right_visible_bar_time and not na(reqFootprint)
)
    //@variable References an array containing a `volume_row` ID for each row in the volume footprint.
    array<volume_row> volumeRowsArray = reqFootprint.rows()

    // Retrieve `volume_row` IDs for the footprint's Point of Control, Value Area High, and Value Area Low rows.
    volume_row poc = reqFootprint.poc()
    volume_row vah = reqFootprint.vah()
    volume_row val = reqFootprint.val()

    // Loop through the array. The `row` variable holds a `volume_row` ID, starting with the one for the *lowest* row.
    for row in volumeRowsArray
        // Get the upper and lower price levels of the current row.
        float upPrice = row.up_price(), float dnPrice = row.down_price()
        // Get the row's "buy" and "sell" volume values and the volume delta.
        float buyVol = row.buy_volume(), float sellVol = row.sell_volume(), float delta = row.delta()
        // Get the row's buy and sell imbalance states.
        bool buyImbalance = row.has_buy_imbalance(), bool sellImbalance = row.has_sell_imbalance()

        //@variable A string representing the row's buy volume, sell volume, volume delta, and imbalances, respectively.
        string boxText = str.format(
            "B: {0} | S: {1} | D: {2} | I: {3}", str.tostring(buyVol, format.volume),
            str.tostring(sellVol, format.volume), str.tostring(delta, format.volume),
            buyImbalance and sellImbalance ? "Both" : buyImbalance ? "Buy" : sellImbalance ? "Sell" : "None"
        )

        // Calculate a green (for positive delta) or red (for negative delta) gradient color based on the row's volume
        // relative to the POC volume.
        color deltaColor = delta >= 0 ? color.green : color.red
        color boxColor = color.from_gradient(
            row.total_volume() / poc.total_volume(),  0, 1, color.new(deltaColor, 100), color.new(deltaColor, 70)
        )
        // Draw a box at the price range of the row, in a separate pane, to display the `boxText` value.
        box rowBox = box.new(
            bar_index, upPrice, bar_index + 1, dnPrice, #787b8650, 1, text = boxText,
            text_color = #787b86, text_halign = text.align_left, bgcolor = boxColor
        )
        // Update the text color and formatting of the box if the current row is a Value Area boundary or the POC.
        if upPrice == vah.up_price() or upPrice == val.up_price()
            rowBox.set_text_color(color.purple)
            rowBox.set_text_formatting(text.format_bold)
        if upPrice == poc.up_price()
            rowBox.set_text_color(chart.fg_color)
            rowBox.set_text_formatting(text.format_bold)
    // Return the POC and VA levels for use in the global scope.
    [poc.up_price(), poc.down_price(), vah.up_price(), val.down_price()]

// Plot the retrieved POC and VA levels on the main chart pane.
plot(pocHigh, "POC top",    chart.fg_color,  5, plot.style_circles, force_overlay = true)
plot(pocLow,  "POC bottom", chart.fg_color,  5, plot.style_circles, force_overlay = true)
plot(vaHigh,  "VA top",     color.purple,  3, plot.style_circles, force_overlay = true)
plot(vaLow,   "VA bottom",  color.purple,  3, plot.style_circles, force_overlay = true)
```
