---
title: "Methods: Built-in methods (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/methods
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Methods: Built-in methods (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-methods.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-methods-3.md
---

# Methods

> Source: https://www.tradingview.com/pine-script-docs/language/methods · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Methods: Built-in methods (cont. 1).

## Built-in methods (cont. 1)

The following script computes Bollinger Bands over a specified number of prices sampled once every n bars. It calls [array.push()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.push) and [array.shift()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.shift) to queue sourceInput values through the sourceArray, then [array.avg()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.avg) and [array.stdev()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.stdev) to compute the sampleMean and sampleDev. The script then uses these values to calculate the highBand and lowBand, which it plots on the chart along with the sampleMean:

```
//@version=6
indicator("Custom Sample BB", overlay = true)

float sourceInput  = input.source(close, "Source")
int   samplesInput = input.int(20, "Samples")
int   n            = input.int(10, "Bars")
float multiplier   = input.float(2.0, "StdDev")

var array<float> sourceArray = array.new<float>(samplesInput)
var float        sampleMean  = na
var float        sampleDev   = na

// Identify if `n` bars have passed.
if bar_index % n == 0
    // Update the queue.
    array.push(sourceArray, sourceInput)
    array.shift(sourceArray)
    // Update the mean and standard deviation values.
    sampleMean := array.avg(sourceArray)
    sampleDev  := array.stdev(sourceArray) * multiplier

// Calculate bands.
float highBand = sampleMean + sampleDev
float lowBand  = sampleMean - sampleDev

plot(sampleMean, "Basis", color.orange)
plot(highBand, "Upper", color.lime)
plot(lowBand, "Lower", color.red)
```

Let's rewrite this code to utilize methods rather than built-in functions. In this version, we have replaced all built-in array.*() function calls in the script with equivalent method calls:

## Built-in methods (cont. 2)

```
//@version=6
indicator("Custom Sample BB", overlay = true)

float sourceInput  = input.source(close, "Source")
int   samplesInput = input.int(20, "Samples")
int   n            = input.int(10, "Bars")
float multiplier   = input.float(2.0, "StdDev")

var array<float> sourceArray = array.new<float>(samplesInput)
var float        sampleMean  = na
var float        sampleDev   = na

// Identify if `n` bars have passed.
if bar_index % n == 0
    // Update the queue.
    sourceArray.push(sourceInput)
    sourceArray.shift()
    // Update the mean and standard deviation values.
    sampleMean := sourceArray.avg()
    sampleDev  := sourceArray.stdev() * multiplier

// Calculate band values.
float highBand = sampleMean + sampleDev
float lowBand  = sampleMean - sampleDev

plot(sampleMean, "Basis", color.orange)
plot(highBand, "Upper", color.lime)
plot(lowBand, "Lower", color.red)
```

Note that:
- We call the array methods using sourceArray.* rather than referencing the [array](https://www.tradingview.com/pine-script-reference/v6/#type_array) namespace.
- We do not include sourceArray as a parameter when we call the methods since they already reference the object.
