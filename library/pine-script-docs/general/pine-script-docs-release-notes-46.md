---
title: "Release notes: 2015"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: 2015."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-45.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-47.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: 2015.

## 2015

### October 2015
- Pine has graduated to v2! The new version of Pine Script added support for if statements, making it easier to write more readable and concise code.

### September 2015
- Added backtesting functionality to Pine Script. It is now possible to create trading strategies, i.e. scripts that can send, modify and cancel orders to buy or sell. Strategies allow you to perform backtesting (emulation of strategy trading on historical data) and forward testing (emulation of strategy trading on real-time data) according to your algorithms. Detailed information about the strategy's calculations and the order fills can be seen in the newly added Strategy Tester tab.

### July 2015
- A new editable parameter allows hiding the plot from the Style menu in the indicator settings so that it is not possible to edit its style. The parameter has been added to all the following functions: all plot-type functions, barcolor(), bgcolor(), hline(), and fill().

### June 2015
- Added two new functions to display custom barsets using PineScipt: plotbar() and plotcandle().

### April 2015
- Added two new shapes to the plotshape() function: shape.labelup and shape.labeldown.
- PineScipt Editor has been improved and moved to a new panel at the bottom of the page.
- Added a new step argument for the input() function, allowing to specify the step size for the indicator's inputs.

### March 2015
- Added support for inputs with the source type to the input() function, allowing to select the data source for the indicator's calculations from its settings.

### February 2015
- Added a new text argument to plotshape() and plotchar() functions.
- Added four new shapes to the plotshape() function: shape.arrowup, shape.arrowdown, shape.square, shape.diamond.

## 2014

### August 2014
- Improved the script sharing capabilities, changed the layout of the Indicators menu and separated published scripts from ideas.

### July 2014
- Added three new plotting functions, plotshape(), plotchar(), and plotarrow() for situations when you need to highlight specific bars on a chart without drawing a line.
- Integrated QUANDL data into Pine Script. The data can be accessed by passing the QUANDL ticker to the security function.

### June 2014
- Added Pine Script sharing, enabling programmers and traders to share their scripts with the rest of the TradingView community.

### April 2014
- Added line wrapping.

### February 2014
- Added support for inputs, allowing users to edit the indicator inputs through the properties window, without needing to edit the Pine script.
- Added self-referencing variables.
- Added support for multiline functions.
- Implemented the type-casting mechanism, automatically casting constant and simple float and int values to series when it is required.
- Added several new functions and improved the existing ones:
  - barssince() and valuewhen() allow you to check conditions on historical data easier.
  - The new barcolor() function lets you specify a color for a bar based on filling of a certain condition.
  - Similar to the barcolor() function, the bgcolor() function changes the color of the background.
  - Reworked the security() function, further expanding its functionality.
  - Improved the fill() function, enabling it to be used more than once in one script.
  - Added the round() function to round and convert float values to integers.

## 2013

- The first version of Pine Script is introduced to all TradingView users, initially as an open beta, on December 13th.

[

Previous

#### FAQ](/pine-script-docs/faq)[

Next

#### Overview](/pine-script-docs/migration-guides/overview)
