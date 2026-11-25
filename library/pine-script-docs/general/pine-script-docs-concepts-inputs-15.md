---
title: "Inputs: Enum input (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/inputs
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Inputs: Enum input (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs-14.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs-16.md
---

# Inputs

> Source: https://www.tradingview.com/pine-script-docs/concepts/inputs · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Inputs: Enum input (cont. 2).

## Enum input (cont. 2)

By default, an enum input displays the titles of all an enum's members within its dropdown. If we supply an options argument to the [input.enum()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.enum) call, it will only allow users to select the members included in that list, e.g.:

```
SignalType sigInput = input.enum(SignalType.long, "Signal type", options = [SignalType.long, SignalType.short])
```

The above options argument specifies that users can only view and select the titles of the long and short fields from the SignalType enum. No other options are allowed:

## Other features affecting inputs

Some parameters of the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) and [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) functions populate a script's “Settings/Inputs” tab with additional inputs. These parameters are timeframe, timeframe_gaps, and calc_bars_count. For example:

```
//@version=6
indicator("MA", "", true, timeframe = "D", timeframe_gaps = false)
plot(ta.vwma(close, 10))
```

## Tips

The design of your script's inputs has an important impact on the usability of your scripts. Well-designed inputs are more intuitively usable and make for a better user experience:
- Choose clear and concise labels (your input's title argument).
- Choose your default values carefully.
- Provide minval and maxval values that will prevent your code from producing unexpected results, e.g., limit the minimal value of lengths to 1 or 2, depending on the type of MA you are using.
- Provide a step value that is congruent with the value you are capturing. Steps of 5 can be more useful on a 0-200 range, for example, or steps of 0.05 on a 0.0-1.0 scale.
- Group related inputs on the same line using inline; bull and bear colors for example, or the width and color of a line.
- When you have many inputs, group them into meaningful sections using group. Place the most important sections at the top.
- Do the same for individual inputs within sections.

It can be advantageous to vertically align different arguments of multiple input.*() calls in your code. When you need to make global changes, this will allow you to use the Editor's multi-cursor feature to operate on all the lines at once.

It is sometimes necessary to use Unicode spaces to achieve optimal alignment in inputs. This is an example:
