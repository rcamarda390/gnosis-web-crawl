---
title: "Techniques: How can I count the occurrences of a condition in the last x bars?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/techniques
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Techniques: How can I count the occurrences of a condition in the last x bars?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques-8.md
---

# Techniques

> Source: https://www.tradingview.com/pine-script-docs/faq/techniques · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Techniques: How can I count the occurrences of a condition in the last x bars?.

## How can I count the occurrences of a condition in the last x bars?

One obvious method is to use a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop to retrospectively review each of the last x bars and check for the condition. However, this method is inefficient, because it examines all bars in range again on every bar, even though it already examined all but the last bar.

In general, using unnecessary, large, or nested [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loops can result in slower processing and longer chart loading times.

The simplest and most efficient method is to use the built-in [math.sum()](https://www.tradingview.com/pine-script-reference/v6/#fun_math.sum) function, and pass it a conditional series to count. This function maintains a running total of the count as each bar is processed, and can take a [simple](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) or [series](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) length.

The following example script uses both of these calculation methods. It also uses a “series” length that adjusts for the first part of the chart, where the number of bars available is less than the length. This way, the functions do not return [na values](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).

## How can I count the occurrences of a condition in the last x bars? (cont. 1)

```
//@version=6
indicator("Number of occurrences demo", overlay = false)

int lengthInput = input.int(100, "Length", minval = 1)

// Condition to count.
bool isUpBar = close > open

// Count using a loop (inefficient).
countWithLoop(bool condition, int length) =>
    int count = 0
    for i = 0 to length - 1
        if condition[i]
            count += 1
    count

// Count using Pine's built-in function. Can be "simple" or "series" length.
countWithSum(bool condition, int length) =>
    float result = math.sum(condition ? 1 : 0, length)

float v1 = countWithSum(isUpBar,  math.min(lengthInput, bar_index + 1))
int   v2 = countWithLoop(isUpBar, math.min(lengthInput, bar_index + 1))
plot(v1, "Efficient count",       color.red,   4)
plot(v2, "Inefficient count",     color.black, 1)
```

## How can I implement an on/off switch?

An on/off switch is a persistent state that can be turned on once, and persists across bars until it is turned off. Scripts can use the [var](by-subject/pine-script-docs/general/pine-script-docs-language-variable-declarations.md) keyword to initialize a variable only once, and maintain its most recent value across subsequent bars unless it is reassigned. Such persistent states can be boolean values, or integers, or any other type.

The following example script show how to implement this. Each instance of the on and off triggers displays with an arrow and the word “On” or “Off”. A green background highlights the bars where the switch is in the “On” state.

```
//@version=6
indicator("On/Off condition example", overlay = true)

bool upBar = close > open

// On/off conditions.
bool triggerOn  = upBar and upBar[1] and upBar[2]
bool triggerOff = not upBar and not upBar[1]

// Switch state is saved across bars.
var bool onOffSwitch = false

// Turn the switch on or off, otherwise persist its state.
onOffSwitch := triggerOn ? true : triggerOff ? false : onOffSwitch

bgcolor(onOffSwitch ? color.new(color.green, 90) : na)
plotchar(triggerOn,  "triggerOn",  "▲", location.belowbar, color.lime, size = size.tiny, text = "On")
plotchar(triggerOff, "triggerOff", "▼", location.abovebar, color.red,  size = size.tiny, text = "Off")
```
