---
title: "Inputs: Session input (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/inputs
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Inputs: Session input (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs-10.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs-12.md
---

# Inputs

> Source: https://www.tradingview.com/pine-script-docs/concepts/inputs · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Inputs: Session input (cont. 1).

## Session input (cont. 1)

Note that:
- This script proposes a default session of “0600-1700”.
- The [input.string()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.string) call uses a tooltip to provide users with help on the format to use to enter day information.
- A complete session string is built by concatenating the two strings the script receives as inputs.
- We explicitly declare the type of our two inputs with the [string](https://www.tradingview.com/pine-script-reference/v6/#type_string) keyword to make it clear those variables will contain a string.
- We detect if the chart bar is in the user-defined session by calling [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) with the session string. If the current bar's [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) value (the time at the bar's [open](https://www.tradingview.com/pine-script-reference/v6/#var_open)) is not in the session, [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) returns [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), so inSession will be true whenever [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) returns a value that is not [na](https://www.tradingview.com/pine-script-reference/v6/#var_na).

## Source input

Source inputs are useful to provide a selection of two types of sources:
- Price values, namely: [open](https://www.tradingview.com/pine-script-reference/v6/#var_open), [high](https://www.tradingview.com/pine-script-reference/v6/#var_high), [low](https://www.tradingview.com/pine-script-reference/v6/#var_low), [close](https://www.tradingview.com/pine-script-reference/v6/#var_close), [hl2](https://www.tradingview.com/pine-script-reference/v6/#var_hl2), [hlc3](https://www.tradingview.com/pine-script-reference/v6/#var_hlc3), and [ohlc4](https://www.tradingview.com/pine-script-reference/v6/#var_ohlc4).
- The values plotted by other scripts on the chart. This can be useful to “link” two or more scripts together by sending the output of one as an input to another script.

This script simply plots the user's selection of source. We propose the [high](https://www.tradingview.com/pine-script-reference/v6/#var_high) as the default value:

```
//@version=6
indicator("Source input", "", true)
srcInput = input.source(high, "Source")
plot(srcInput, "Src", color.new(color.purple, 70), 6)
```

This shows a chart where, in addition to our script, we have loaded an “Arnaud Legoux Moving Average” indicator. See here how we use our script's source input widget to select the output of the ALMA script as an input into our script. Because our script plots that source in a light-purple thick line, you see the plots from the two scripts overlap because they plot the same value:
