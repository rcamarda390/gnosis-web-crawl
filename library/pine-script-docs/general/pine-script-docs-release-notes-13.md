---
title: "Release notes: August 2025"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: August 2025."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-12.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-14.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: August 2025.

## August 2025

We’ve updated the maximum length for [strings](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md). Previously, a “string” value could not exceed 4,096 characters. Now, strings can contain up to 40,960 encoded characters.

#### Pine Editor changes

The Pine Editor is moving from the bottom panel to the side panel. This change will happen in phases over the following weeks.

By default, the new editor view overlays on the right side of the screen. For wider screens, a split-view mode is available, which automatically adjusts the chart’s width to keep it visible alongside the editor. With this new vertical orientation, users can easily edit code and view other tabs such as the “Strategy Tester” or “Replay Trading” tabs at the same time.

The vertical editor view includes a word wrap feature, which enables users to read or modify long lines of code without scrolling horizontally. Note that word wrapping is only a visual feature; it does not change the source code’s structure or line numbering. Users can activate or deactivate word wrapping with the Alt + Z/Option + Z hotkey.

## July 2025

All input*() functions feature a new parameter: active. This parameter specifies whether users can change the value of the input in the “Settings/Inputs” tab. If true, users can change the input’s value. If false, the input is grayed out, and users cannot change the value. Programmers can use this parameter to define inputs whose states depend on the values of other inputs. For example:

```
//@version=6
indicator("Active input demo")

//@variable The length for the RSI calculation.
int rsiLengthInput = input.int(14, "RSI length")

string GRP1 = "Smoothing"
//@variable If `true`, the script applies smoothing based on the two inputs below.
//          If `false`, it does not apply smoothing, and those inputs are grayed out.
bool enableSmoothingInput = input.bool(false, "Enable", group = GRP1)

//@variable The length of the EMA for smoothing the RSI.
int smoothLengthInput = input.int(9, "Length", 1, inline = "01", group = GRP1, active = enableSmoothingInput)
//@variable The strength of the smoothing. If 1, the result is the EMA of the RSI.
//          If less than 1, the result is a mix between the EMA and the original RSI.
float mixInput = input.float(1.0, "Mix", 0, 1, 0.01, inline = "01", group = GRP1, active = enableSmoothingInput)

//@variable The RSI of `close`.
float rsi = ta.rsi(close, rsiLengthInput)
//@variable The smoothed RSI.
float smoothed = ta.ema(rsi, enableSmoothingInput ? smoothLengthInput : 1)
//@variable The mixture between `rsi` and `smoothed`, based on the inputs.
float osc = enableSmoothingInput ? (1.0 - mixInput) * rsi + mixInput * smoothed : rsi

// Make horizontal lines, and fill the space between `obLine` and `osLine`.
obLine = hline(70)
hline(50)
osLine = hline(30)
fill(obLine, osLine, color.new(color.purple, 90))
// Plot the `osc` series.
plot(osc, "Custom RSI")
```

## July 2025 (cont. 1)

We’ve added a new syminfo.* variable:
- [syminfo.current_contract](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.current_contract) – The ticker identifier of the underlying contract, if the current symbol is a continuous futures contract; [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) otherwise.

## June 2025

Libraries can now export user-defined constant variables. Exported variables must be of the “int”, “float”, “bool”, “color”, or “string” type and include the [const](https://www.tradingview.com/pine-script-reference/v6/#type_const) keyword in their declaration. For example:

```
//@version=6
library("MyConstants")

export const float SILVER_RATIO = 1.0 + math.sqrt(2)
```
