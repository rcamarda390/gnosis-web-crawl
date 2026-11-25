---
title: "pine-script-docs errors--RE10139: How do I fix this? (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/RE10139
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use pine-script-docs errors--RE10139: How do I fix this? (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-re10139.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-re10139-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-re10139-4.md
---

# pine-script-docs errors--RE10139

> Source: https://www.tradingview.com/pine-script-docs/errors/RE10139 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--RE10139: How do I fix this? (cont. 1).

## How do I fix this? (cont. 1)

Below, we modified the script’s custom function to return a two-item [tuple](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). On the last bar, the function returns the BOP value and the array’s ID. On all previous bars, it returns only the BOP value and an [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) array ID. The script requests the result of a call to this revised function. It plots the retrieved BOP value on each bar, then calculates and displays the requested array’s average in a table on the last bar if the retrieved array ID is not [na](https://www.tradingview.com/pine-script-reference/v6/#var_na):

## How do I fix this? (cont. 2)

```
//@version=6
indicator("Return the last state only demo")

//@variable User-input length for calculating average of BOP values.
int avgLengthInput = input.int(5, "Average BOP Length", minval = 1)

//@function Inserts a BOP value into a persistent array and returns a tuple. The tuple's second item is the
//          ID of a BOP array on the last bar, and `na` on other bars.
dataFunction() =>
    //@variable Stores the ID of a persistent "float" array.
    var array<float> dataArray = array.new<float>(0)
    // Push a new BOP percentage into the array.
    float bop = (close - open) / (high - low) * 100
    dataArray.push(bop)
    // Return a tuple. The first item is the BOP value, and the second is the `dataArray` ID on the last bar only.
    [bop, barstate.islast ? dataArray : na]

// This request returns a valid array ID only when `barstate.islast == true` on the "1D" timeframe. On all previous bars,
// the `reqData` ID is `na`, and no copy of the `dataFunction()` call's internal array is stored in the main context.
[latestValue, reqData] = request.security(syminfo.tickerid, "1D", dataFunction())

// Calculate the average and draw a table on the last chart bar if the `reqData` ID is not `na`.
if barstate.islast and not na(reqData)
    // Assign the last value stored in the `reqData` array to the `latestValue` variable.
    latestValue := reqData.last()
    //@variable The number of elements in the `reqData` array.
    int dataSize = reqData.size()
    //@variable References a slice containing the recent BOP values to use in the average.
    array<float> lastValues = reqData.slice(math.max(dataSize - avgLengthInput, 0), dataSize)
    // Calculate the average of the values accessed by the `lastValues` slice.
    float avgBOP = lastValues.avg()
    // Display latest average value in a single-cell table.
    var table displayTable = table.new(position.bottom_right, 1, 1, color.purple)
    displayTable.cell(
        0, 0, "Avg of last " + str.tostring(avgLengthInput) + " BOPs: " + str.tostring(avgBOP, "##.##") + "%",
        text_color = color.white
    )

// Display the latest BOP value and the average in a separate pane.
hline(0, "Zero line", color.gray, hline.style_dotted)
plot(latestValue, "BOP", latestValue >= 0 ? color.aqua : color.orange, style = plot.style_columns)
```
