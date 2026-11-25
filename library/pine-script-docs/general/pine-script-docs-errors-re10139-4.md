---
title: "pine-script-docs errors--RE10139: How do I fix this? (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/RE10139
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use pine-script-docs errors--RE10139: How do I fix this? (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-re10139.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-re10139-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-re10139-5.md
---

# pine-script-docs errors--RE10139

> Source: https://www.tradingview.com/pine-script-docs/errors/RE10139 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--RE10139: How do I fix this? (cont. 3).

## How do I fix this? (cont. 3)

#### Return IDs on some bars

If a script needs to access a requested collection or other object in its main context, but not on every bar, structure the request to use [conditional structures](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md) or expressions that return the object’s ID on only necessary bars, and [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) on other bars. The logic in the script’s main context can then handle the [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) gaps in the requested series as necessary.

Suppose we want to modify our [initial script](by-subject/pine-script-docs/general/pine-script-docs-errors-re10139.md) to calculate the average, high, and low daily BOP for each completed month. We can structure the script’s request to collect BOP values across the days in each month and return an array ID for the necessary calculations only after a month ends. The dataFunction() function in the following script version pushes BOP values for each bar in a month into an array and returns a two-item tuple. The tuple contains the BOP value and the array’s ID only on the first bar of a month. On other bars, the tuple contains the BOP value and an [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) ID. The script uses a call to this updated function in its data request. On bars where the requested array ID is not [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), the script calculates the average, high, and low values from that array, then assigns the results to persistent variables for plotting:

## How do I fix this? (cont. 4)

```
//@version=6
indicator("Return IDs on some bars demo")

//@function Inserts a BOP value into a persistent array and returns a tuple. The tuple's second item is the
//          ID of a BOP array on the first bar of each month, and `na` on other bars.
dataFunction() =>
    //@variable Stores the ID of a persistent "float" array.
    var array<float> dataArray = array.new<float>(0)
    //@variable Temporarily saves the BOP value from the opening bar of each month.
    var float openBOP = na
    //@variable Is `true` on the first bar of each month, and `false` on other bars.
    bool isNewMonth = timeframe.change("1M")
    // Clear the array and push the `openBOP` value into it on the month's second bar.
    if isNewMonth[1]
        dataArray.clear()
        if not na(openBOP)
            dataArray.push(openBOP)
        openBOP := na
    // Push a new BOP percentage into the array.
    float bop = (close - open) / (high - low) * 100
    // Save the `bop` value to the `openBOP` variable on the month's first bar, and to the array on other bars.
    switch
        isNewMonth => openBOP := bop
        => dataArray.push(bop)
    // Return a tuple. The first item is the BOP value. The second is the `dataArray` ID on the first bar of the month.
    [bop, isNewMonth ? dataArray : na]

// This request returns a valid array ID as its second item only on the first daily bar of each month.
// On other bars, the second item is `na`, so no copy of the `dataFunction()` call's array is saved in the main context.
[latestValue, reqData] = request.security(syminfo.tickerid, "1D", dataFunction())

// Declare persistent variables to store average, high, and low values calculated from the `reqData` array.
var float avgBOP = na, var float hiBOP  = na, var float loBOP  = na
// Update the variables on each bar where the `reqData` ID is not `na`.
if not na(reqData)
    avgBOP := reqData.avg(), hiBOP := reqData.max(), loBOP := reqData.min()

// Display the latest BOP value alongside the average, high, and low in a separate pane.
hline(0, "Zero line", color.gray, hline.style_dotted)
plot(latestValue, "BOP", latestValue >= 0 ? color.aqua : color.orange, style = plot.style_columns)
plot(avgBOP, "Avg BOP", color.purple, linewidth = 3)
plot(hiBOP, "High BOP", color.green)
plot(loBOP, "Low BOP", color.red)
```
