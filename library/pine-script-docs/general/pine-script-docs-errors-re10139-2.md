---
title: "pine-script-docs errors--RE10139: Requesting collections and other objects with ​request.*()​ calls (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/RE10139
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use pine-script-docs errors--RE10139: Requesting collections and other objects with ​request.*()​ calls (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-re10139.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-re10139-3.md
---

# pine-script-docs errors--RE10139

> Source: https://www.tradingview.com/pine-script-docs/errors/RE10139 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--RE10139: Requesting collections and other objects with ​request.*()​ calls (cont. 1).

## Requesting collections and other objects with ​request.*()​ calls (cont. 1)

```
//@version=6
indicator("Request exceeding memory limits demo")

//@variable User-input length for calculating average of BOP values.
int avgLengthInput = input.int(5, "Average BOP Length", minval = 1)

//@function Inserts a BOP value into a persistent array and returns the array's ID.
dataFunction() =>
    //@variable Stores the ID of a persistent "float" array.
    var array<float> dataArray = array.new<float>(0)
    // Push a new BOP percentage into the array.
    float bop = (close - open) / (high - low) * 100
    dataArray.push(bop)
    // Return the array's ID.
    dataArray

// This request executes a `dataFunction()` call on data for the "1D" timeframe and returns the ID of a copied array.
// Storing a copy of the requested array for each bar requires a lot of memory. Therefore, this request can easily
// cause the script to exceed its memory limit.
array<float> reqData = request.security(syminfo.tickerid, "1D", dataFunction())

//@variable The latest BOP value from the `reqData` array, or `na` if the requested ID is `na` or the array is empty.
float latestValue = na
//@variable The average of the latest specified number of BOP values.
float avgBOP = na

if not na(reqData)
    // Assign the last value stored in the `reqData` array to the `latestValue` variable.
    latestValue := reqData.last()
    //@variable The number of elements in the `reqData` array.
    int dataSize = reqData.size()
    //@variable References a slice containing the recent BOP values to use in the average.
    array<float> lastValues = reqData.slice(math.max(dataSize - avgLengthInput, 0), dataSize)
    // Calculate the average of the values accessed by the `lastValues` slice.
    avgBOP := lastValues.avg()

// Display the latest BOP value and the average in a separate pane.
hline(0, "Zero line", color.gray, hline.style_dotted)
plot(latestValue, "BOP", latestValue >= 0 ? color.aqua : color.orange, style = plot.style_columns)
plot(avgBOP, "Avg BOP", color.purple, linewidth = 3)
```

## How do I fix this?

Optimize the script’s data requests and limit the data returned by the requests to ensure that only the minimum required data is preserved in memory.

The typical solution to minimize the saved data from a request depends on the script’s requirements:
- If the script must access only the latest state of a requested collection or other object, structure the request to return that object’s ID on the last bar only.
- If the script must access a requested object in the main context only when specific conditions occur, structure the request to not return the object’s ID when it is not required.
- If the script performs specific calculations on data from a requested collection or other object, and it does not require access to that object in other parts of the main context, structure the request to perform those calculations internally and return the result rather than returning the object’s ID.

The sections below explore these scenarios using the initial example above.

#### Return the last state only

If a script requires only the latest state of a requested collection, use a [conditional structure](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md) or expression with [barstate.islast](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.islast) as the condition to limit retrieving a copy of that collection to the last bar where the latest state is available.

For example, suppose we want our [initial script](by-subject/pine-script-docs/general/pine-script-docs-errors-re10139.md) to plot the BOP value and display the current average in a [table](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md). Users cannot see the past results displayed by a table as the script loads on historical bars. Only the final result as of the latest bar is visible to users. Therefore, to minimize the script’s memory demands, we can structure the script’s request to return a usable ID on the last bar only.
