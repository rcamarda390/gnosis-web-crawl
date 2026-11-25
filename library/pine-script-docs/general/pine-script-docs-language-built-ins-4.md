---
title: "Built-ins: Built-in functions (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/built-ins
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Built-ins: Built-in functions (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-built-ins.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-built-ins-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-built-ins-5.md
---

# Built-ins

> Source: https://www.tradingview.com/pine-script-docs/language/built-ins · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Built-ins: Built-in functions (cont. 1).

## Built-in functions (cont. 1)

- Functions to request data from other symbols or timeframes in the request namespace: [request.dividends()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.dividends), [request.earnings()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.earnings), [request.financial()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.financial), [request.quandl()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.quandl), [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security), [request.splits()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.splits).
- Functions to manipulate strings in the str namespace: [str.format()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format), [str.length()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.length), [str.tonumber()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.tonumber), [str.tostring()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.tostring), etc.
- Functions used to define the input values that script users can modify in the script's “Settings/Inputs” tab, in the input namespace: [input()](https://www.tradingview.com/pine-script-reference/v6/#fun_input), [input.color()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.color), [input.int()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.int), [input.session()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.session), [input.symbol()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.symbol), etc.
- Functions used to manipulate colors in the color namespace: [color.from_gradient()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.from_gradient), [color.rgb()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.rgb), [color.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_color.new), etc.

## Built-in functions (cont. 2)

Some functions do not return a result but are used for their side effects, which means they do something, even if they don't return a result:
- Functions used as a declaration statement defining one of three types of Pine scripts, and its properties. Each script must begin with a call to one of these functions: [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator), [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) or [library()](https://www.tradingview.com/pine-script-reference/v6/#fun_library).
- Plotting or coloring functions: [bgcolor()](https://www.tradingview.com/pine-script-reference/v6/#fun_bgcolor), [plotbar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotbar), [plotcandle()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotcandle), [plotchar()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotchar), [plotshape()](https://www.tradingview.com/pine-script-reference/v6/#fun_plotshape), [fill()](https://www.tradingview.com/pine-script-reference/v6/#fun_fill).
- Strategy functions placing orders, in the strategy namespace: [strategy.cancel()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.cancel), [strategy.close()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.close), [strategy.entry()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.entry), [strategy.exit()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.exit), [strategy.order()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy.order), etc.
