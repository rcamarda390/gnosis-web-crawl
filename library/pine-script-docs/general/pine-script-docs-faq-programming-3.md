---
title: "Programming: How can I plot numeric values so that they don’t affect the indicator’s scale?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/programming
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Programming: How can I plot numeric values so that they don’t affect the indicator’s scale?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-programming.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-programming-2.md
---

# Programming

> Source: https://www.tradingview.com/pine-script-docs/faq/programming · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Programming: How can I plot numeric values so that they don’t affect the indicator’s scale?.

## How can I plot numeric values so that they don’t affect the indicator’s scale?

Plotting numerical values on the main chart pane can distort the price scale if the values differ too much from the price.

One way around this is not to plot the values on the chart, but use the Data Window to inspect them. Add display = display.data_window to the [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) call, and the values are visible in the Data Window for any single historical or realtime bar that the cursor hovers over.

Another option is to set the script to display in a separate pane by using overlay = false in the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) declaration. The user needs to delete and re-add the script to the chart if this parameter is changed. Plot the numeric values to track in the separate pane, and draw the rest of the script visuals on the main chart pane by using the force_overlay parameter.

Additionally, right-clicking on the scale on the chart brings out the dropdown menu. The “Scale Price Chart Only” option there makes it so the Auto mode of the chart scale only takes the chart itself into account, without adjusting for plots or other graphics of all indicators that overlay that chart.

 [

Previous

####   Other data and timeframes  ](/pine-script-docs/faq/other-data-and-timeframes) [

Next

####  Strategies   ](/pine-script-docs/faq/strategies)

## On this page[

- What does “scope” mean?](#what-does-scope-mean)[
- How can I convert a script to a newer version of Pine Script®?](#how-can-i-convert-a-script-to-a-newer-version-of-pine-script)[
- Can I access the source code of “invite-only” or “closed-source” scripts?](#can-i-access-the-source-code-of-invite-only-or-closed-source-scripts)[
- Is Pine Script an object-oriented language?](#is-pine-script-an-object-oriented-language)[
- How can I access the source code of built-in indicators?](#how-can-i-access-the-source-code-of-built-in-indicators)[
- How can I examine the value of a string in my script?](#how-can-i-examine-the-value-of-a-string-in-my-script)[
- How can I visualize my script’s conditions?](#how-can-i-visualize-my-scripts-conditions)[
- How can I make the console appear in the editor?](#how-can-i-make-the-console-appear-in-the-editor)[
- How can I plot numeric values so that they don’t affect the indicator’s scale?](#how-can-i-plot-numeric-values-so-that-they-dont-affect-the-indicators-scale)
