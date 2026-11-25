---
title: "Built-ins: Built-in functions (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/built-ins
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Built-ins: Built-in functions (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-built-ins.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-built-ins-4.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-built-ins-6.md
---

# Built-ins

> Source: https://www.tradingview.com/pine-script-docs/language/built-ins · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Built-ins: Built-in functions (cont. 3).

## Built-in functions (cont. 3)

- Strategy functions returning information on indivdual past trades, in the strategy namespace: [strategy.closedtrades.entry_bar_index()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.closedtrades.entry_bar_index), [strategy.closedtrades.entry_price()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.closedtrades.entry_price), [strategy.closedtrades.entry_time()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.closedtrades.entry_time), [strategy.closedtrades.exit_bar_index()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.closedtrades.exit_bar_index), [strategy.closedtrades.max_drawdown()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.closedtrades.max_drawdown), [strategy.closedtrades.max_runup()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.closedtrades.max_runup), [strategy.closedtrades.profit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.closedtrades.profit), etc.
- Functions to generate alert events: [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) and [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition).

Other functions return a result, but we don't always use it, e.g.: [hline()](https://www.tradingview.com/pine-script-reference/v6/#fun_hline), [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot), [array.pop()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.pop), [label.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_label.new), etc.

## Built-in functions (cont. 4)

All built-in functions are defined in the Pine Script [v6 Reference Manual](https://www.tradingview.com/pine-script-reference/v6/). You can click on any of the function names listed here to go to its entry in the Reference Manual, which documents the function's signature, i.e., the list of parameters it accepts and the qualified type of the value(s) it returns (a function can return more than one result). The Reference Manual entry will also list, for each parameter:
- Its name.
- The qualified type of the value it requires (we use argument to name the values passed to a function when calling it).
- If the parameter is required or not.

All built-in functions have one or more parameters defined in their signature. Not all parameters are required for every function.

Let's look at the [ta.vwma()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.vwma) function, which returns the volume-weighted moving average of a source value. This is its entry in the Reference Manual:

The entry gives us the information we need to use it:
- What the function does.
- Its signature (or definition):

```

ta.vwma(source, length) → series float
```

- The parameters it includes: source and length
- The qualified type of the result it returns: “series float”.
- An example showing it in use: plot(ta.vwma(close, 15)).
- An example showing what it does, but in long form, so you can better understand its calculations. Note that this is meant to explain — not as usable code, because it is more complicated and takes longer to execute. There are only disadvantages to using the long form.
- The “RETURNS” section explains exacty what value the function returns.
- The “ARGUMENTS” section lists each parameter and gives the critical information concerning what qualified type is required for arguments used when calling the function.
- The “SEE ALSO” section refers you to related Reference Manual entries.
