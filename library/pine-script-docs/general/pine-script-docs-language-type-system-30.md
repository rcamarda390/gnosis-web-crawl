---
title: "Type system: ​na​ value (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/type-system
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Type system: ​na​ value (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-29.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-type-system-31.md
---

# Type system

> Source: https://www.tradingview.com/pine-script-docs/language/type-system · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Type system: ​na​ value (cont. 3).

## ​na​ value (cont. 3)

Best practices often involve replacing occurrences of undefined values in the code to prevent them from propagating in a script’s calculations. There are three ways to replace [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values with defined values in a script’s calculations, depending on the type:
- For the “int”, “float”, and “color” types, scripts can use the [nz()](https://www.tradingview.com/pine-script-reference/v6/#fun_nz) function to replace [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values with a type-specific default value (0 for “int”, 0.0 for “float”, or #00000000 for “color”) or a specified replacement.
- Alternatively, scripts can use the [fixnan()](https://www.tradingview.com/pine-script-reference/v6/#fun_fixnan) function to replace [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values of the above types in a series with the latest non-na value from that series’ history.
- For other types such as “string”, scripts can test for an undefined value using the [na()](https://www.tradingview.com/pine-script-reference/v6/#fun_na) function and replace it if the function returns true.

The following line of code uses the [nz()](https://www.tradingview.com/pine-script-reference/v6/#fun_nz) function to replace the value of close[1] with the current bar’s [open](https://www.tradingview.com/pine-script-reference/v6/#var_open) value if the expression’s result is [na](https://www.tradingview.com/pine-script-reference/v6/#var_na). This logic prevents the code from returning [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) on the first bar, where there is no previous [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) value for the [ [] ](https://www.tradingview.com/pine-script-reference/v6/#op_%5B%5D) operator to access:

## ​na​ value (cont. 4)

```
//@variable Holds `true` if the current `close` value is above the previous `close` (or the current `open` if the previous `close` is `na`).
bool risingClose = close > nz(close[1], open)
```

Replacing [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values to avoid unintended results is especially helpful when a calculation involves data that can persist across bars.

For example, the script below declares a global allTimeHigh variable using the [var](https://www.tradingview.com/pine-script-reference/v6/#kw_var) keyword, meaning the variable is initialized only on the first bar and persists on all subsequent bars. On each bar, the script updates the variable with the result of a [math.max()](https://www.tradingview.com/pine-script-reference/v6/#fun_math.max) call that returns the maximum between the current allTimeHigh and [high](https://www.tradingview.com/pine-script-reference/v6/#var_high) values, then plots the result.

This script plots [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) instead of the chart’s all-time high on every bar. The allTimeHigh variable has an initial value of [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), and the [math.max()](https://www.tradingview.com/pine-script-reference/v6/#fun_math.max) function cannot compare [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) to the current value of [high](https://www.tradingview.com/pine-script-reference/v6/#var_high). Therefore, the function call consistently returns [na](https://www.tradingview.com/pine-script-reference/v6/#var_na):
