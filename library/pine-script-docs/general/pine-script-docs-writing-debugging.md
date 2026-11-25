---
title: "Debugging"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/debugging
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Debugging."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-2.md
---

# Debugging

> Source: https://www.tradingview.com/pine-script-docs/writing/debugging · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Debugging.

## Introduction

TradingView’s close integration between the Pine Editor and the Supercharts interface enables efficient, interactive debugging of Pine Script® code. Pine scripts can create dynamic outputs in multiple locations, on and off the chart. Programmers can use these outputs to validate their scripts’ behaviors and ensure everything works as expected.

Understanding the most effective tools and methods for inspecting a script helps programmers quickly find and fix potential problems in their code, which improves the overall coding experience. This page explains the script outputs that are the most useful for debugging, along with helpful tips and techniques.

TipEffective debugging in the Pine Script environment requires an understanding of the [Execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md), [Time series](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) structure, and [Type system](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md). We recommend reviewing these topics, along with [string formatting](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md), which the following techniques often use.

## Common debug outputs

Pine scripts can create outputs in several ways, each of which has different advantages. While programmers can use any of them to debug their code, some outputs are more optimal for debugging than others.

The functions in the log.* namespace log interactive messages in the [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) pane. These logging functions are the most convenient and flexible tools for debugging Pine code. Scripts can call log.*() functions on any execution from global or local scopes, enabling programmers to analyze historical and realtime script behaviors in depth with minimal code, for example:

```
//@version=6
indicator("Common debug outputs - Pine Logs")

//@variable The natural logarithm of the current `high - low` range.
float logRange = math.log(high - low)

// Plot the `logRange`.
plot(logRange, "logRange")

if barstate.isconfirmed
    // Generate an "error" or "info" message on the confirmed bar, depending on whether `logRange` is defined.
    switch
        na(logRange) => log.error("Undefined `logRange` value.")
        =>              log.info("`logRange` value: " + str.tostring(logRange))
else
    // Generate a "warning" message for unconfirmed values.
    log.warning("Unconfirmed `logRange` value: " + str.tostring(logRange))
```

Pine [drawings](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) display visuals in the main chart pane or the script’s separate pane. Although they do not output results in other locations, such as the Data Window or Pine Logs pane, drawings provide convenient ways to visualize a script’s data and logic within global or local scopes. [Labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) are the most flexible drawings for debugging, because they can display colored shapes with formatted text and tooltips at any available chart location, for example:
