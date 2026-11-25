---
title: "Alerts: Can I use variable messages with alertcondition()?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/alerts
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Alerts: Can I use variable messages with alertcondition()?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-alerts.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-alerts-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-alerts-8.md
---

# Alerts

> Source: https://www.tradingview.com/pine-script-docs/faq/alerts · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Alerts: Can I use variable messages with alertcondition()?.

## Can I use variable messages with alertcondition()?

The message parameter of the [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition) function requires a “const string” argument, which cannot change after compilation. However, the “string” can include [placeholders](by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md), which an alert substitutes with corresponding dynamic values from a script each time it fires.

The script below demonstrates two [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition) calls whose message arguments include placeholders for dynamic values. Each time alerts from these triggers occur, the message displays information about the current chart’s exchange, symbol, price, and volume:

```
//@version=6
indicator("Placeholder demo", overlay = false)

[macdLine, signalLine, histLine] = ta.macd(close, 12, 26, 9)
plot(macdLine,   "MACD",   color.blue)
plot(signalLine, "Signal", color.orange)
plot(histLine,   "Hist.",  color.red, style = plot.style_histogram)

bool crossUp = ta.crossover(macdLine,  signalLine)
bool crossDown = ta.crossunder(macdLine, signalLine)

alertcondition(crossUp, "MACD Cross Up",   "MACD cross up on {{exchange}}:{{ticker}}\nprice = {{close}}\nvolume = {{volume}}")
alertcondition(crossDown, "MACD Cross Down", "MACD cross down on {{exchange}}:{{ticker}}\nprice = {{close}}\nvolume = {{volume}}")
```

## How can I include values that change in my alerts?

The method for including dynamic values in alert messages varies with the type of alert trigger:
- The [alertcondition()](https://www.tradingview.com/pine-script-reference/v6/#fun_alertcondition) function accepts a “const string” message argument that can contain placeholders for dynamic values. See [Can I use variable messages with alertcondition()?](by-subject/pine-script-docs/general/pine-script-docs-faq-alerts.md) for more information.
- The [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) function accepts “series string” message arguments, which allows the convenient creation of dynamic messages that use a script’s calculated values. See [this section](by-subject/pine-script-docs/general/pine-script-docs-faq-alerts.md) for an example.
- Order fill alerts can use “series string” values and placeholders. Refer to the example [here](by-subject/pine-script-docs/general/pine-script-docs-faq-alerts.md).

## How can I get custom alerts on many symbols?

To manage alerts across multiple symbols using a custom script, one option is to set an individual alert on each symbol. There is no automated method to set the same alert across many symbols simultaneously in a single action. It’s also important to note that the TradingView [screener](https://www.tradingview.com/screener/) uses built-in filters and does not support custom Pine Script® code.

Scripts can retrieve data from other contexts (symbols, timeframes, and modifiers such as non-standard chart calculations and extended sessions) using the functions in the request namespace. With these functions, programmers can design scripts that retrieve data from up to 40 or 64 unique contexts, depending on their plan. Search for “[screener](https://www.tradingview.com/scripts/search/screener/)” in the Community scripts for in-depth examples.

Here is an example incorporating three symbols. The checkForAlert() function calls [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) to fetch data from a specified context and evaluate the user-defined checkForRsiConditions() function using that data. Then, the function calls [alert()](https://www.tradingview.com/pine-script-reference/v6/#fun_alert) using the result to create an alert trigger. The script calls this function three times, creating distinct alert triggers for each specified symbol:
