---
title: "Operators: ​[]​ history-referencing operator (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/operators
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Operators: ​[]​ history-referencing operator (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-operators.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-operators-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-operators-5.md
---

# Operators

> Source: https://www.tradingview.com/pine-script-docs/language/operators · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Operators: ​[]​ history-referencing operator (cont. 1).

## ​[]​ history-referencing operator (cont. 1)

When the same code is executed on the next bar, the fourth in the dataset, close will now contain the closing price of that bar, and the same close[1] used in your code will now refer to the “close” of the third bar in the dataset. The close of the first bar in the dataset will now be close[3], and this time close[4] will return [na](https://www.tradingview.com/pine-script-reference/v6/#var_na).

In the Pine Script runtime environment, as your code is executed once for each historical bar in the dataset, starting from the left of the chart, Pine Script is adding a new element in the series at index 0 and pushing the pre-existing elements in the series one index further away. Arrays, in comparison, can have constant or variable sizes, and their content or indexing structure is not modified by the runtime environment. Pine Script series are thus very different from arrays and only share familiarity with them through their indexing syntax.

When the market for the chart's symbol is open and the script is executing on the chart's last bar, the realtime bar, [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) returns the value of the current price. It will only contain the actual closing price of the realtime bar the last time the script is executed on that bar, when it closes.

Pine Script has a variable that contains the number of the bar the script is executing on: [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index). On the first bar, [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) is equal to 0 and it increases by 1 on each successive bar the script executes on. On the last bar, [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) is equal to the number of bars in the dataset minus one.

## ​[]​ history-referencing operator (cont. 2)

There is another important consideration to keep in mind when using the [] operator in Pine Script. We have seen cases when a history reference may return the [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) value. [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) represents a value which is not a number and using it in any expression will produce a result that is also [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) (similar to [NaN](https://en.wikipedia.org/wiki/NaN)). Such cases often happen during the script's calculations in the early bars of the dataset, but can also occur in later bars under certain conditions. If your code does not explicitly handle these special cases using the [na()](https://www.tradingview.com/pine-script-reference/v6/#fun_na) and [nz()](https://www.tradingview.com/pine-script-reference/v6/#fun_nz) functions, [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) values can introduce invalid results in your script’s calculations that can affect calculations all the way to the realtime bar.

These are all valid uses of the [ [] ](https://www.tradingview.com/pine-script-reference/v6/#op_%5B%5D) operator:

```
high[10]
ta.sma(close, 10)[1]
ta.highest(high, 10)[20]
close > nz(close[1], open)
```

Note that the [ [] ](https://www.tradingview.com/pine-script-reference/v6/#op_%5B%5D) operator can only be used once on the same value. This is not allowed:

```
close[1][2] // Error: incorrect use of [] operator
```

## Operator precedence

The order of calculations is determined by the operators' precedence. Operators with greater precedence are calculated first. Below is a list of operators sorted by decreasing precedence:

|  Precedence |  Operator |
|  9 |  [] |
|  8 |  unary +, unary -, not |
|  7 |  *, /, % |
|  6 |  +, - |
|  5 |  >, <, >=, <= |
|  4 |  ==, != |
|  3 |  and |
|  2 |  or |
|  1 |  ?: |

If in one expression there are several operators with the same precedence, then they are calculated left to right.

If the expression must be calculated in a different order than precedence would dictate, then parts of the expression can be grouped together with parentheses.
