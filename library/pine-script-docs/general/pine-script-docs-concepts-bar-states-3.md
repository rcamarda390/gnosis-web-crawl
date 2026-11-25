---
title: "Bar states: Example"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/bar-states
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Bar states: Example."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-bar-states.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-bar-states-2.md
---

# Bar states

> Source: https://www.tradingview.com/pine-script-docs/concepts/bar-states · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Bar states: Example.

## Example

Here is an example of a script using barstate.* variables:

```
//@version=6
indicator("Bar States", overlay = true, max_labels_count = 500)

stateText() =>
    string txt = ""
    txt += barstate.isfirst     ? "isfirst\n"     : ""
    txt += barstate.islast      ? "islast\n"      : ""
    txt += barstate.ishistory   ? "ishistory\n"   : ""
    txt += barstate.isrealtime  ? "isrealtime\n"  : ""
    txt += barstate.isnew       ? "isnew\n"       : ""
    txt += barstate.isconfirmed ? "isconfirmed\n" : ""
    txt += barstate.islastconfirmedhistory ? "islastconfirmedhistory\n" : ""

labelColor = switch
    barstate.isfirst                => color.fuchsia
    barstate.islastconfirmedhistory => color.gray
    barstate.ishistory              => color.silver
    barstate.isconfirmed            => color.orange
    barstate.isnew                  => color.red
    => color.yellow

label.new(bar_index, na, stateText(), yloc = yloc.abovebar, color = labelColor)
```

Note that:
- Each state's name will appear in the label's text when it is true.
- There are five possible colors for the label's background:
  - fuchsia on the first bar
  - silver on historical bars
  - gray on the last confirmed historical bar
  - orange when a realtime bar is confirmed (when it closes and becomes an elapsed realtime bar)
  - red on the realtime bar's first execution
  - yellow for other executions of the realtime bar

We begin by adding the indicator to the chart of an open market, but before any realtime update is received. Note how the last confirmed history bar is identified in #1, and how the last bar is identified as the last one, but is still considered a historical bar because no realtime updates have been received.

Let's look at what happens when realtime updates start coming in:

## Example (cont. 1)

Note that:
- The realtime bar is red because it is its first execution, because barstate.isnew is true and barstate.ishistory is no longer true, so our [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch) structure determing our color uses the barstate.isnew => color.red branch. This will usually not last long because on the next update barstate.isnew will no longer be true so the label's color will turn yellow.
- The label of elapsed realtime bars is orange because those bars were not historical bars when they closed. Accordingly, the barstate.ishistory => color.silver branch in the [switch](https://www.tradingview.com/pine-script-reference/v6/#kw_switch) structure was not executed, but the next one, barstate.isconfirmed => color.orange was.

This last example shows how the realtime bar's label will turn yellow after the first execution on the bar. This is the way the label will usually appear on realtime bars:

[

Previous

#### Alerts](/pine-script-docs/concepts/alerts)[

Next

#### Chart information](/pine-script-docs/concepts/chart-information)

## On this page[

- Introduction](#introduction)[
- Bar state built-in variables](#bar-state-built-in-variables)[
- barstate.isfirst](#barstateisfirst)[
- barstate.islast](#barstateislast)[
- barstate.ishistory](#barstateishistory)[
- barstate.isrealtime](#barstateisrealtime)[
- barstate.isnew](#barstateisnew)[
- barstate.isconfirmed](#barstateisconfirmed)[
- barstate.islastconfirmedhistory](#barstateislastconfirmedhistory)[
- Example](#example)
