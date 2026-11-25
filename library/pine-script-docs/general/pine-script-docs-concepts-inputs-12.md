---
title: "Inputs: Time input"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/inputs
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Inputs: Time input."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs-11.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs-13.md
---

# Inputs

> Source: https://www.tradingview.com/pine-script-docs/concepts/inputs · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Inputs: Time input.

## Time input

The [input.time()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.time) function creates a time input, which converts a user-specified date and time, in the chart’s [time zone](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md), into a time zone-agnostic [UNIX timestamp](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md). The timestamp represents the absolute number of milliseconds elapsed since 00:00:00 UTC on January 1, 1970. The input’s defval argument can be any “const int” value, including the value returned by the single-argument overload of the [timestamp()](https://www.tradingview.com/pine-script-reference/v6/#fun_timestamp) function.

The [input.time()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.time) function generates two fields: one for the date and the other for the time of day. Additionally, it adds a vertical marker to the chart. Users can change the input time either by moving this marker or by updating the value in the “Settings/Inputs” tab.

This simple script highlights the chart background for each bar whose opening time is past the date and time specified in a time input’s fields. This script defines the [input.time()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.time) call’s default argument as the result of a [timestamp()](https://www.tradingview.com/pine-script-reference/v6/#fun_timestamp) call that calculates the UNIX timestamp corresponding to December 27, 2024, at 09:30 in UTC-5:

## Time input (cont. 1)

```
//@version=6
indicator("Time input demo", overlay = true)

//@variable A millisecond UNIX timestamp calculated from a specified date and time.
//          The input date and time are values in the chart's time zone, but the resulting UNIX timestamp
//          is time zone-agnostic.
int dateAndTimeInput = input.time(timestamp("27 Dec 2024 09:30 -0500"), "Date and time")

//@variable Is `true` if the bar's opening time is beyond the input date and time; `false` otherwise.
bool barIsLater = time > dateAndTimeInput

// Highlight the background when `barIsLater` is `true`.
bgcolor(barIsLater ? color.new(color.blue, 70) : na, title = "Bar opened later highlight")
```

Note that:
- The vertical line to the left of the background highlight is visible when selecting the script’s status line or opening the “Settings” menu. Moving this line changes the input timestamp. Users can also change the time by choosing “Reset points” from the script’s “More” menu and selecting a new point directly on the chart.
- Changing the time zone in the chart’s settings can change the values shown in the input fields. However, the underlying UNIX timestamp does not change because it is unaffected by time zones.
- Users can pair time inputs with [price inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) to create interactive chart points. See the next section to learn more.
