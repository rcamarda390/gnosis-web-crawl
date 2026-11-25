---
title: "Loops: ​while​ loops (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/loops
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Loops: ​while​ loops (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-13.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-loops-15.md
---

# Loops

> Source: https://www.tradingview.com/pine-script-docs/language/loops · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Loops: ​while​ loops (cont. 2).

## ​while​ loops (cont. 2)

Because a [while](https://www.tradingview.com/pine-script-reference/v6/#kw_while) loop’s execution depends on its condition remaining true, and the condition might not change on a specific iteration, the precise number of expected iterations might not be knowable before the loop begins. Therefore, [while](https://www.tradingview.com/pine-script-reference/v6/#kw_while) loops are often helpful in scenarios where the exact loop boundaries are unknown.

The script below tracks when the chart’s [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) crosses outside Keltner Channels with a user-specified length and channel width. When the price crosses outside the current bar’s channel, the script draws a [box](https://www.tradingview.com/pine-script-reference/v6/#type_box) highlighting all the previous consecutive bars with [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) values within that price window. The script uses a [while](https://www.tradingview.com/pine-script-reference/v6/#kw_while) loop to analyze past bars’ prices and incrementally adjust the left side of each new [box](https://www.tradingview.com/pine-script-reference/v6/#type_box) until the drawing covers all the latest consecutive bars in the current range:

## ​while​ loops (cont. 3)

```
//@version=6
indicator("`while` loop demo", "Price window boxes", true)

//@variable The length of the channel.
int lengthInput = input.int(20, "Channel length", 1, 4999)
//@variable The width multiplier of the channel.
float widthInput = input.float(2.0, "Width multiplier", 0)

//@variable The `lengthInput`-bar EMA of `close` prices.
float ma = ta.ema(close, lengthInput)
//@variable The `lengthInput`-bar ATR, multiplied by the `widthInput`.
float atr = ta.atr(lengthInput) * widthInput
//@variable The lower bound of the channel.
float channelLow = ma - atr
//@variable The upper bound of the channel.
float channelHigh = ma + atr

//@variable Is `true` when the `close` price is outside the current channel range, `false` otherwise.
bool priceOutsideChannel = close < channelLow or close > channelHigh

// Check if the `close` crossed outside the channel range, then analyze the past bars within the current range.
if priceOutsideChannel and not priceOutsideChannel[1]
    //@variable A box that highlights consecutive past bars within the current channel's price window.
    box windowBox = box.new(
         bar_index, channelHigh, bar_index, channelLow, border_width = 2, bgcolor = color.new(color.gray, 85)
     )
    //@variable The lookback index for box adjustment. The `while` loop increments this value on each iteration.
    int i = 1
    // Use a `while` loop to look backward through close` prices. The loop iterates as long as the past `close`
    // from `i` bars ago is between the current bar's `channelLow` and `channelHigh`.
    while close[i] >= channelLow and close[i] <= channelHigh
        // Adjust the left side of the box.
        windowBox.set_left(bar_index - i)
        // Add 1 to the `i` value to check the `close` from the next bar back on the next iteration.
        i += 1

// Plot the `channelLow` and `channelHigh` for visual reference.
plot(channelLow, "Channel low")
plot(channelHigh, "Channel high")
```

## ​while​ loops (cont. 4)

Note that:
- The left and right edges of [boxes](by-subject/pine-script-docs/general/pine-script-docs-visuals-lines-and-boxes.md) sit within the horizontal center of their respective bars, meaning that each drawing spans from the middle of the first consecutive bar to the middle of the last bar within each window.
- This script uses the i variable as a [history-referencing](by-subject/pine-script-docs/general/pine-script-docs-language-operators.md) index within the conditional expression the [while](https://www.tradingview.com/pine-script-reference/v6/#kw_while) loop checks on each iteration. The variable does not behave as a loop counter, as the iteration boundaries are unknown. The loop executes its local block repeatedly until the condition becomes false.
