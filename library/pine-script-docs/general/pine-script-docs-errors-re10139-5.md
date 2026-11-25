---
title: "pine-script-docs errors--RE10139: How do I fix this? (cont. 5)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/RE10139
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use pine-script-docs errors--RE10139: How do I fix this? (cont. 5)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-re10139.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-re10139-4.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-re10139-6.md
---

# pine-script-docs errors--RE10139

> Source: https://www.tradingview.com/pine-script-docs/errors/RE10139 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--RE10139: How do I fix this? (cont. 5).

## How do I fix this? (cont. 5)

#### Return calculated results

If a script requires the result of a calculation involving a collection or other large object, and the script does not need to access that object in its main context, define a function that performs the calculation and returns the result directly rather than returning the underlying object’s ID. Then, use a call to that function as the expression argument in the request.*() call. Avoiding returning object references from requested contexts altogether when they are unnecessary helps minimize memory demands.

For example, we can directly resolve the error in our [initial script](by-subject/pine-script-docs/general/pine-script-docs-errors-re10139.md) by structuring the custom dataFunction() function to perform the average calculation and return the result without returning an array ID on any bar. The function in the script version below returns a tuple containing only the BOP and average value. The script requests the result of a call to the updated function and directly plots the calculated values. With this change, the request does not cause any copies of the dataFunction() call’s internal array to persist in memory in the main context:

## How do I fix this? (cont. 6)

```
//@version=6
indicator("Return calculated results demo")

//@variable User-input length for calculating average of BOP values.
int avgLengthInput = input.int(5, "Average BOP Length", minval = 1)

//@function Calculates and returns the BOP and average BOP values.
//          The function uses an array internally but does not return its ID.
dataFunction() =>
    //@variable Stores the ID of a persistent "float" array.
    var array<float> dataArray = array.new<float>(0)
    // Push a new BOP percentage into the array.
    float bop = (close - open) / (high - low) * 100
    dataArray.push(bop)
    //@variable The number of elements in the `reqData` array.
    int dataSize = dataArray.size()
    //@variable References a slice containing the recent BOP values to use in the average.
    array<float> lastValues = dataArray.slice(math.max(dataSize - avgLengthInput, 0), dataSize)
    // Return a tuple containing only the BOP and average values.
    [bop, lastValues.avg()]

// This request returns the BOP and average directly. It does not return an array ID.
// Therefore, no copies of the `dataFunction()` call's internal array are saved in the main context.
[latestValue, avgBOP] = request.security(syminfo.tickerid, "1D", dataFunction())

// Display the latest BOP value and the average in a separate pane.
hline(0, "Zero line", color.gray, hline.style_dotted)
plot(latestValue, "BOP", latestValue >= 0 ? color.aqua : color.orange, style = plot.style_columns)
plot(avgBOP, "Avg BOP", color.purple, linewidth = 3)
```
