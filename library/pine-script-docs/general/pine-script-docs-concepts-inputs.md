---
title: "Inputs"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/inputs
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Inputs."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs-2.md
---

# Inputs

> Source: https://www.tradingview.com/pine-script-docs/concepts/inputs · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Inputs.

## Introduction

Inputs receive values that users can change from a script's “Settings/Inputs” tab. By utilizing inputs, programmers can write scripts that users can more easily adapt to their preferences.

The following script plots a 20-bar [simple moving average (SMA)](https://www.tradingview.com/support/solutions/43000502589) using a call to the [ta.sma()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.sma) function. While it is straightforward to write, the code is not very flexible because the function call uses specific source and length arguments that users cannot change without modifying the code:

```
//@version=6
indicator("MA", "", true)
plot(ta.sma(close, 20))
```

If we write our script this way instead, it becomes much more flexible, as users can select the source and the length values they want to use from the “Settings/Inputs” tab without changing the source code:

```
//@version=6
indicator("MA", "", true)
sourceInput = input(close, "Source")
lengthInput = input(20, "Length")
plot(ta.sma(sourceInput, lengthInput))
```

Inputs are only accessible while a script runs on a chart. Users can access script inputs from the “Settings” dialog box. To open this dialog, users can:
- Double-click on the name of an on-chart indicator
- Right-click on the script's name and choose the “Settings” item from the dropdown menu
- Choose the “Settings” item from the “More” menu icon (three dots) that appears when hovering over the indicator's name on the chart
- Double-click on the indicator's name from the Data Window (fourth icon down to the right of the chart)

The “Settings” dialog always contains the “Style” and “Visibility” tabs, which allow users to specify their preferences about the script's visuals and the chart timeframes that can display its outputs.

When a script contains calls to input.*() functions, an “Inputs” tab also appears in the “Settings” dialog box.

## Introduction (cont. 1)

Scripts process inputs when users add them to the chart or change the values in the script's “Settings/Inputs” tab. Any changes to a script's inputs prompt it to re-execute across all available data using the new specified values.

## Input functions

Pine Script® features the following input functions:
- [input()](https://www.tradingview.com/pine-script-reference/v6/#fun_input)
- [input.int()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.int)
- [input.float()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.float)
- [input.bool()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.bool)
- [input.color()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.color)
- [input.string()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.string)
- [input.text_area()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.text_area)
- [input.timeframe()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.timeframe)
- [input.symbol()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.symbol)
- [input.source()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.source)
- [input.session()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.session)
- [input.time()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.time)
- [input.price()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.price)
- [input.enum()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.enum)

Scripts create input widgets in the “Inputs” tab that accept different types of inputs based on their input.*() function calls. By default, each input appears on a new line of the “Inputs” tab in the order of the input.*() calls. Programmers can also organize inputs in different ways by using the input.*() functions' group and inline parameters. See [this section](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) below for more information.

Our [Style guide](by-subject/pine-script-docs/general/pine-script-docs-writing-style-guide.md) recommends placing input.*() calls at the beginning of the script.
