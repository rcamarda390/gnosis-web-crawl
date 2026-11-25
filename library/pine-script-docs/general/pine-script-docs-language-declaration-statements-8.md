---
title: "Declaration statements: ​format​ and ​precision​ (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/declaration-statements
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Declaration statements: ​format​ and ​precision​ (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-7.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-9.md
---

# Declaration statements

> Source: https://www.tradingview.com/pine-script-docs/language/declaration-statements · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Declaration statements: ​format​ and ​precision​ (cont. 4).

## ​format​ and ​precision​ (cont. 4)

```
//@version=6
indicator("`format.volume` demo", format = format.volume)

//@variable The number of bars over which to calculate the average volume.
int lengthInput = input.int(14, "Average length", minval = 1)

//@variable A red color if `close < open`, and green otherwise. The color is 50% transparent if `volume <= volume[1]`.
color volColor = switch
    volume > volume[1] => close < open ? color.red : color.green
    => close < open ? color.new(color.red, 50) : color.new(color.green, 50)

// Because this call does not include a `format` argument, it inherits `format.volume` rules.
plot(volume, "Volume", volColor, style = plot.style_columns)
// By contrast, this call uses `format.price` rules, because the `format` argument here
// *overrides* the script's default plot format.
plot(ta.sma(volume, lengthInput), "Avg volume", color.blue, linewidth = 2, format = format.price)
```

## ​max_bars_back​

The max_bars_back parameter of the declaration statement, if it has a specified argument, sets the initial maximum history-referencing length for each series in a script. It accepts an “int” value from 0 to 5000, representing the number of past data points maintained in memory for all variables and expressions.

As a script executes, Pine’s runtime system stores data for each variable and expression across bars in fixed-length [historical buffers](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md). The script can access past bar data from these buffers by using the [ [] history-referencing operator](/pine-script-docs/language/operators/#-history-referencing-operator) or the [built-in functions](by-subject/pine-script-docs/general/pine-script-docs-language-built-ins.md) that reference history internally. For example, the expression close[10] retrieves the last saved value of the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) variable from 10 bars back.

By default, the system automatically sizes each historical buffer by analyzing the historical references that the script executes as it loads across historical bars. For resource efficiency, each buffer typically contains only enough past data to accommodate the script’s historical references, but not more. For instance, if a script requests the value of a variable from up to 500 bars back as it loads across a chart’s history, the buffer for that variable typically includes data for only the latest 500 past bars.

## ​max_bars_back​ (cont. 1)

In most cases, this automatic sizing process accommodates a script’s historical references without issues. Therefore, manually setting the sizes of historical buffers is often unnecessary. However, in some cases, the system might fail to determine appropriate buffer sizes on its own, resulting in a [runtime error](by-subject/pine-script-docs/general/pine-script-docs-errors-re10143.md). One possible way to resolve that error is to set the default size of the script’s historical buffers in advance by including a max_bars_back argument in the declaration statement.

Before using this parameter, ensure that all or most of the series in the script actually require historical buffers with the same specific size. Manually setting buffers in a script to use a specific size when unnecessary can negatively impact the script’s performance. If only specific series require manually sized buffers, either of the following approaches is far more efficient:
- Use the [max_bars_back()](https://www.tradingview.com/pine-script-reference/v6/#fun_max_bars_back) function to set the sizes of only the problematic historical buffers.
- Structure the script’s history-referencing operations to request the maximum required amount of history on the first bar.

See the [historical buffer limit](by-subject/pine-script-docs/general/pine-script-docs-errors-re10143.md) error page to learn more. For advanced details about the workings of historical buffers, refer to the [Historical buffers](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) section of the [Execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) page.
