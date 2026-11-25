---
title: "Other timeframes and data: Requesting footprints on other datasets (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: Requesting footprints on other datasets (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-75.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-77.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: Requesting footprints on other datasets (cont. 1).

## Requesting footprints on other datasets (cont. 1)

The script uses a [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call with request.footprint(ticksInput)[1] as the expression argument and [barmerge.lookahead_on](https://www.tradingview.com/pine-script-reference/v6/#const_barmerge.lookahead_on) as the [lookahead](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) argument to fetch the last confirmed [footprint](https://www.tradingview.com/pine-script-reference/v6/#type_footprint) ID for the selected timeframe. If the result is not [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) at the start of the current HTF period, the script compares each row’s volume to the volume of the POC row in a [for…in](https://www.tradingview.com/pine-script-reference/v6/#kw_for...in) loop, and draws boxes to project the levels of rows whose volume meets the specified threshold. Each box uses a volume-based gradient color, where blue hues correspond to rows with lower volume, and orange hues correspond to rows with higher volume:

## Requesting footprints on other datasets (cont. 2)

```
//@version=6
indicator("Requesting footprints on other datasets demo", overlay = true, behind_chart = false, max_boxes_count = 500)

//@variable The higher timeframe for which to request footprint data.
string htfInput = input.timeframe("1D", "Higher timeframe")
//@variable The size of each footprint row, expressed in ticks.
int ticksInput = input.int(100, "Ticks per row", minval = 1)
//@variable The minimum percentage of POC volume required to qualify a footprint row as a high-volume node.
float hvInput = input.float(50.0, "High-volume threshold (% of POC)", 0.0, 100.0)

// Raise an error if the specified timeframe is not higher than the chart's timeframe.
if barstate.isfirst and timeframe.in_seconds(htfInput) <= timeframe.in_seconds()
    runtime.error("The requested timeframe must be higher than the chart's timeframe.")

//@variable The ID of the *last confirmed* `footprint` object from the higher TF, or `na` when new data is not available.
//          The `request.security()` call includes `barmerge.gaps_on`, because the script requires the data only on the
//          *first bar* of each new HTF period.
footprint htfFootprint = request.security(
    syminfo.tickerid, htfInput, request.footprint(ticksInput)[1], barmerge.gaps_on, barmerge.lookahead_on
)

if not na(htfFootprint)
    //@variable References the `volume_row` object for the footprint's POC row.
    volume_row pocRow = htfFootprint.poc()
    //@variable The POC row's total volume.
    float pocVol = pocRow.total_volume()
    //@variable The minimum volume required for a high-volume row.
    float minVol = pocVol * hvInput / 100
    // Loop through all `volume_row` IDs stored in the array created by `htfFootprint.rows()`.
    for row in htfFootprint.rows()
        //@variable The current row's total volume.
        float rowVol = row.total_volume()
        // Skip the rest of the current iteration if the row's total volume is less than the required volume.
        if rowVol < minVol
            continue
        // Draw a box across the current period at the confirmed row's price levels if its volume meets the threshold,
        // and color the box using a volume-based gradient.
        color boxColor = color.from_gradient(rowVol, minVol, pocVol, #2196f3, #ff9800)
        box.new(
            time, row.up_price(), time_close(htfInput), row.down_price(), boxColor,
            xloc = xloc.bar_time, bgcolor = color.new(boxColor, 50),
            text = str.tostring(rowVol, format.volume), text_color = #000000
        )
```
