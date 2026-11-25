---
title: "Inputs: Input function parameters (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/inputs
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Inputs: Input function parameters (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs-4.md
---

# Inputs

> Source: https://www.tradingview.com/pine-script-docs/concepts/inputs · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Inputs: Input function parameters (cont. 1).

## Input function parameters (cont. 1)

An optional string that offers more information about the input. Using a tooltip argument displays a question mark icon to the right of the input field, which shows the tooltip’s text when users hover over it. The tooltip string supports newline (\n) characters.

Note that if multiple input widgets appear on the same line (using inline), the tooltip always appears to the right of the rightmost field and displays the text of the last tooltip argument specified in the line.

inline

Using the same inline argument in multiple input*() calls displays their input widgets on the same line in the “Inputs” tab. The tab’s width limits the amount of input widgets that can fit on one line; longer lines are automatically wrapped. The inline string is case-sensitive, so input*() calls must use the same characters and letter case in their inline arguments to appear in the same line. Unlike the group heading, the inline string does not appear in the “Inputs” tab.

For consistent input alignment in the “Settings/Inputs” tab, specify a title for only the first input in any one line. For more information, see the page for the warning [The inputs with the ​inline​ argument ​“X”​ might not align correctly in the “Settings/Inputs” tab](https://www.tradingview.com/pine-script-docs/errors/CW10026).

group

Using the same group argument in any number of input*() calls groups the inputs in an organized section in the “Inputs” tab. The string used as the group argument becomes the section’s heading. The group string is case-sensitive, so input*() calls must use the same characters and letter case in their group arguments to appear in the same section.

 display

## Input function parameters (cont. 2)

Controls whether the input value appears next to the script title in the status line and Data Window. It accepts the following values: [display.all](https://www.tradingview.com/pine-script-reference/v6/#const_display.all), [display.status_line](https://www.tradingview.com/pine-script-reference/v6/#const_display.status_line), [display.data_window](https://www.tradingview.com/pine-script-reference/v6/#const_display.data_window), or [display.none](https://www.tradingview.com/pine-script-reference/v6/#const_display.none). The default is [display.all](https://www.tradingview.com/pine-script-reference/v6/#const_display.all) for all input types except “bool” and “color” inputs, which use [display.none](https://www.tradingview.com/pine-script-reference/v6/#const_display.none) by default.

Note that the input value always appears in the “Inputs” tab, regardless of the display argument.

active

Controls whether users can change the input value in the “Inputs” tab; it is true by default. If false, the input field appears dimmed and users cannot change its value. This parameter accepts an “input bool” argument, so an input’s active state can depend on the value of other inputs.

For example, if a script uses a “bool” showAverageInput toggle to show or hide an average line, we can use active = showAverageInput in other inputs related to the average, such as averageLengthInput or averageColorInput, to enable them only when users select the “Show average” checkbox.

options

A list specifying the possible values that this input can have. This parameter accepts a [tuple](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md), which is a comma-separated list of elements enclosed in square brackets (e.g., ["ON", "OFF"], [1, 2, 3], [myEnum.On, myEnum.Off]). These elements appear in a dropdown widget, from which users can select only one value at a time. If an input uses the options parameter, the defval value must be one of the list’s elements.

minval
