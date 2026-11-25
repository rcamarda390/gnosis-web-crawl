---
title: "Visuals: How can I color the chart’s background on a condition detected on the last bar?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/visuals
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Visuals: How can I color the chart’s background on a condition detected on the last bar?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-visuals-16.md
---

# Visuals

> Source: https://www.tradingview.com/pine-script-docs/faq/visuals · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Visuals: How can I color the chart’s background on a condition detected on the last bar?.

## How can I color the chart’s background on a condition detected on the last bar?

The usual way to color the chart background is by calling the [bgcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_bgcolor) function, which colors the chart background for the bar on which it is called. The background for a particular bar cannot be changed on later bars, and bars cannot be colored retroactively, using this method.

To color the entire chart background based on a condition detected on the last bar, one workaround is to use a table sized to the visible area of the chart, and color the background of the cell. See this example in the page on [tables](https://www.tradingview.com/pine-script-docs/concepts/tables/#coloring-the-charts-background).

[

Previous

#### Variables and operators](/pine-script-docs/faq/variables-and-operators)

## On this page[

- Why can’t I use a plot in an if or for statement?](#why-cant-i-use-a-plot-in-an-if-or-for-statement)[
- Can I plot diagonals between two points on the chart?](#can-i-plot-diagonals-between-two-points-on-the-chart)[
- Using plots](#using-plots)[
- Using lines](#using-lines)[
- How can I plot a line with gaps?](#how-can-i-plot-a-line-with-gaps)[
- How do I plot a line using start/stop criteria?](#how-do-i-plot-a-line-using-startstop-criteria)[
- How can I plot a support or trend line?](#how-can-i-plot-a-support-or-trend-line)[
- Plotting support and resistance](#plotting-support-and-resistance)[
- Plotting trend lines](#plotting-trend-lines)[
- How can I use colors in my indicator plots?](#how-can-i-use-colors-in-my-indicator-plots)[
- How do I make my indicator plot in the main chart pane?](#how-do-i-make-my-indicator-plot-in-the-main-chart-pane)[
- How can I plot vertical lines on a chart?](#how-can-i-plot-vertical-lines-on-a-chart)[
- By drawing lines](#by-drawing-lines)[
- By plotting histograms](#by-plotting-histograms)[
- By coloring the background](#by-coloring-the-background)[
- How can I toggle hline() levels on and off?](#how-can-i-toggle-hline-levels-on-and-off)[
- How can I draw lines or labels into the future?](#how-can-i-draw-lines-or-labels-into-the-future)[
- Using bar_index](#using-bar_index)[
- Using time](#using-time)[
- How can I keep only the last n number of drawings?](#how-can-i-keep-only-the-last-n-number-of-drawings)[
- Using a *.all array](#using-a-all-array)[
- Using an array as a queue](#using-an-array-as-a-queue)[
- Is it possible to draw geometric shapes?](#is-it-possible-to-draw-geometric-shapes)[
- Drawing with polylines](#drawing-with-polylines)[
- Drawing with lines](#drawing-with-lines)[
- How can I color the chart’s background on a condition detected on the last bar?](#how-can-i-color-the-charts-background-on-a-condition-detected-on-the-last-bar)
