---
title: "Techniques: How can I accumulate a value for two exclusive states?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/techniques
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Techniques: How can I accumulate a value for two exclusive states?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques-14.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques-16.md
---

# Techniques

> Source: https://www.tradingview.com/pine-script-docs/faq/techniques · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Techniques: How can I accumulate a value for two exclusive states?.

## How can I accumulate a value for two exclusive states?

Consider a simple indicator defined by two exclusive states: buy and sell. The indicator cannot be in both buy and sell states simultaneously. In the buy state, the script accumulates the [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume) of shares being traded. In the sell state, the accumulation of volume begins again from zero.

There are different ways to code this kind of logic. See the FAQ entry [“How can I alternate conditions”](by-subject/pine-script-docs/general/pine-script-docs-faq-techniques.md) for an example of using an [enum](by-subject/pine-script-docs/general/pine-script-docs-language-enums.md) to manage two exclusive states. The following example script uses two boolean variables to do the same thing.

Additionally, this script demonstrates the concept of events and states. An event is a condition that occurs on one or more arbitrary bars. A state is a condition that persists over time. Typically, programmers use events to turn states on and off. In turn, states can allow or prevent other processing.

The script plots arrows for events, which are based on rising or falling values of the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) price. These events determine which of the two exclusive states is active; the script colors the background according to the current state. The script accumulates bullish and bearish volume only in the corresponding bullish or bearish state, displaying it in a Weis Wave fashion.

## How can I accumulate a value for two exclusive states? (cont. 1)

```
//@version=6
indicator("Cumulative volume", "")

bool upEvent = ta.rising(close,  2)
bool dnEvent = ta.falling(close, 2)

var bool upState = false, var bool dnState = false
// When the right event occurs, turn the state on; when a counter-event occurs, turn it off; otherwise, persist it.
upState := upEvent ? true : dnEvent ? false : upState
dnState := upEvent ? false : dnEvent ? true : dnState

var float volUp = na, var float volDn = na

if upState  // For every bar that we are in the up state,
    volUp += volume  // sum the up volume.
if dnState
    volDn += volume

if upEvent  // If we change state to up,
    volDn := 0  // reset the down volume.
if dnEvent
    volUp := 0

plot(+volUp, "Up Volume", color.green,  4, plot.style_columns)
plot(-volDn, "Dn Volume", color.maroon, 4, plot.style_columns)
plotchar(upEvent, "Up Event", "▲", location.bottom, color.green,  size = size.tiny)
plotchar(dnEvent, "Dn Event", "▼", location.top,    color.maroon, size = size.tiny)
bgcolor(upState ? color.new(color.green, 90) : dnState ? color.new(color.red, 90) : na)
```

Note that:
- Equivalent logic using ternary conditions is smaller and potentially more efficient, but not as easy to read, extend, or debug. This more verbose logic illustrates the concepts of events and states, which can apply to many types of scripting problems. This logic is an extension of the on-off switch in the FAQ entry [“How can I implement an on/off switch?”](by-subject/pine-script-docs/general/pine-script-docs-faq-techniques.md).
- When using states, it is important to make the conditions for resetting states explicit, to avoid unforeseen problems.
- Displaying all events and states during script development, either on the chart or in the Data Window, helps debugging.
