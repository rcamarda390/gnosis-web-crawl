---
title: "Inputs: String input"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/inputs
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Inputs: String input."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs-8.md
---

# Inputs

> Source: https://www.tradingview.com/pine-script-docs/concepts/inputs · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Inputs: String input.

## String input

The [input.string()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.string) function creates a string input with either a single-line text field or a dropdown menu of predefined text options. Other input.*() functions also return “string” values. However, most of them are specialized for specific tasks, such as defining timeframes, symbols, and sessions.

If a call to the [input.string()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.string) function includes an options argument, it creates a dropdown menu containing the listed options. Otherwise, the call creates a text field that parses user-input text into a “string” value.

Like the [input.text_area()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.text_area) function, the [input.string()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.string) text can contain up to 40,960 characters, including horizontal whitespaces. However, because the input’s field in the “Settings/Inputs” tab is narrow, [input.string()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.string) is best suited for defining small strings or for providing a quick set of input options for customizing calculations.

The simple script below contains two [input.string()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.string) calls. The first call creates a text field for defining the timezone argument of two [str.format_time()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format_time) calls. It allows users to supply any text representing a [time zone](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) in UTC-offset or IANA formats. The second call creates a dropdown input with three preset options that determine the text shown in the drawn [labels](by-subject/pine-script-docs/general/pine-script-docs-visuals-text-and-shapes.md) ("Open time", "Close time", or "Both"):

## String input (cont. 1)

```
//@version=6
indicator("String input demo", overlay = true)

//@variable A "string" specifying a UTC offset or IANA identifier for time zone specification.
string timezoneInput = input.string("America/New_York", "Time zone")
//@variable A "string" specifying whether the labels show opening times, closing times, or both.
string displayModeInput = input.string("Both", "Display mode", ["Open time", "Close time", "Both"])

// Express the bar's `time` and `time_close` as formatted dates and times in the `timezoneInput` time zone.
string openText  = str.format_time(time,       timezone = timezoneInput)
string closeText = str.format_time(time_close, timezone = timezoneInput)

//@variable A formatted "string" containing the `openText`, `closeText`, or both, based on the `displayModeInput`.
string displayText = switch displayModeInput
    "Open time"  => str.format("TZ: {0}\nOpen: {1}", timezoneInput, openText)
    "Close time" => str.format("TZ: {0}\nClose: {1}", timezoneInput, closeText)
    =>              str.format("TZ: {0}\nOpen: {1}\nClose: {2}", timezoneInput, openText, closeText)

// Draw a label at the bar's `high` to show the `displayText`.
label.new(bar_index, high, displayText)
```

Note that:
- An alternative way to provide a strict list of input options is to use an [enum input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md), which constructs a dropdown menu based on the members of an [enum type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md).
- In contrast to string declarations in code, the text field from a string input treats an input backslash (\) as a literal character. Therefore, the [input.string()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.string) function does not parse input [escape sequences](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) such as \n.
