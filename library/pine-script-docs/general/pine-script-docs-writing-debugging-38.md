---
title: "Debugging: Debugging objects of UDTs (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/debugging
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Debugging: Debugging objects of UDTs (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-37.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-39.md
---

# Debugging

> Source: https://www.tradingview.com/pine-script-docs/writing/debugging · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Debugging: Debugging objects of UDTs (cont. 1).

## Debugging objects of UDTs (cont. 1)

```
//@version=6
indicator("Debugging objects of UDTs demo")

//@type              A structure for storing time and price information once every `sampleMult` bars.
//@field prices      References an array of "float" price values.
//@field times       References an array of "int" UNIX timestamps.
//@field sampleMult  Number of bars per sample.
type Data
    array<float> prices
    array<int>   times
    int          sampleMult

//@variable The initial seed for the `math.random()` function.
int seedInput = input.int(1234, "Seed", 1)

//@variable References a `Data` object with arrays of 10 elements and a pseudorandom `sampleMult` value.
var Data data = Data.new(array.new<float>(10), array.new<int>(10), int(math.random(1, 11, seedInput)))

// Queue new data through the `prices` and `times` arrays of the `Data` object once every `data.sampleMult` bars.
if bar_index % data.sampleMult == 0
    data.prices.push(close)
    data.times.push(time)
    data.prices.shift()
    data.times.shift()

//@variable The time-based slope calculated from the `data` array fields.
float slope = array.covariance(data.prices, data.times) / data.times.variance()

// Plot the `slope` value.
plot(slope, "Slope", slope > 0 ? color.teal : color.maroon, 3)
```

To verify and understand the script’s calculations, we can extract information from the Data object’s fields and inspect the data with [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) or other outputs.

The script version below includes a [log.info()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.info) call inside the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure. The call displays [formatted text](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) representing information from the Data object’s prices, times, and length fields in the Pine Logs pane. Now, we can view each change to the object’s data to confirm the script’s behavior:

## Debugging objects of UDTs (cont. 2)

```
//@version=6
indicator("Debugging objects of UDTs demo")

//@type              A structure for storing time and price information once every `sampleMult` bars.
//@field prices      References an array of "float" price values.
//@field times       References an array of "int" UNIX timestamps.
//@field sampleMult  Number of bars per sample.
type Data
    array<float> prices
    array<int>   times
    int          sampleMult

//@variable The initial seed for the `math.random()` function.
int seedInput = input.int(1234, "Seed", 1)

//@variable References a `Data` object with arrays of 10 elements and a pseudorandom `sampleMult` value.
var Data data = Data.new(array.new<float>(10), array.new<int>(10), int(math.random(1, 11, seedInput)))

// Queue new data through the `prices` and `times` arrays of the `Data` object once every `data.sampleMult` bars.
if bar_index % data.sampleMult == 0
    data.prices.push(close)
    data.times.push(time)
    data.prices.shift()
    data.times.shift()

    // Log formatted text containing information from the `Data` object's `prices`, `times`, and `sampleMult`
    // fields with the "info" or "warning" level.
    string fString = "Data object fields:\n\nprices: {0}\n\ntimes: {1}\n\nsampleMult: {2}\n-------"
    switch
        barstate.isconfirmed => log.info(fString, str.tostring(data.prices), str.tostring(data.times), data.sampleMult)
        => log.warning(fString, str.tostring(data.prices), str.tostring(data.times), data.sampleMult)

//@variable The time-based slope calculated from the `data` array fields.
float slope = array.covariance(data.prices, data.times) / data.times.variance()

// Plot the `slope` value.
plot(slope, "Slope", slope > 0 ? color.teal : color.maroon, 3)
```
