---
title: "Declaration statements: ​dynamic_requests​ (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/declaration-statements
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Declaration statements: ​dynamic_requests​ (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-12.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-14.md
---

# Declaration statements

> Source: https://www.tradingview.com/pine-script-docs/language/declaration-statements · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Declaration statements: ​dynamic_requests​ (cont. 2).

## ​dynamic_requests​ (cont. 2)

```
//@version=6
indicator("Conditional dynamic requests demo", overlay = true, behind_chart = false, dynamic_requests = true)

//@variable The number of bars to use in the WMA calculation.
int lengthInput = input.int(5, "WMA length", minval = 1)
//@variable Specifies whether to retrieve a higher-timeframe WMA.
bool htfRequestInput = input.bool(true, "Show higher-timeframe WMA")
//@variable A higher-timeframe string for the data request.
string timeframeInput = input.timeframe("1W", "Higher timeframe", active = htfRequestInput)

//@variable The weighted moving average of `hl2` values over the specified length.
float chartWMA = ta.wma(hl2, lengthInput)

//@variable The WMA calculated on the higher timeframe if the `htfRequestInput` value is `true`, and `na` otherwise.
float requestedWMA = na

if htfRequestInput
    // Raise an error if the specified timeframe is *not* higher than the chart's timeframe.
    if timeframe.in_seconds(timeframeInput) <= timeframe.in_seconds(timeframe.period)
        runtime.error("The requested timeframe must be higher than the chart's timeframe.")

    // Execute the `request.security()` call for the higher-timeframe request.
    // The call works in this `if` structure because the declaration statement enables dynamic requests.
    // If we change the `dynamic_requests` argument to `false`, this call causes a *compilation error*.
    requestedWMA := request.security(
        syminfo.tickerid, timeframeInput, ta.wma(hl2, lengthInput)[1], lookahead = barmerge.lookahead_on
    )

// Plot the chart WMA and the optional HTF WMA.
plot(chartWMA,     "Chart WMA", color.teal,   4)
plot(requestedWMA, "HTF WMA",   color.purple, 4)
```

## ​dynamic_requests​ (cont. 3)

Note that:
- The script behaves the same if we remove the dynamic_requests argument from the declaration statement, because the default argument is true.
- If we change the dynamic_requests argument to false, the [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call causes a compilation error because the script cannot use it inside the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) statement. To resolve the error without enabling dynamic requests, programmers must move the call to the global scope.
- Users can change the “Higher timeframe” input in the “Settings/Inputs” tab only if they select the “Show higher-timeframe WMA” checkbox, because the [input.timeframe()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.timeframe) call includes the argument active = htfRequestInput to control when the input is active. See the [Input function parameters](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) section of the [Inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) page to learn more about active and other input parameters.

To learn more about the request.*() functions and the differences between dynamic and non-dynamic requests, refer to the [Other timeframes and data](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) page.

## ​strategy()​

The [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) function declares that the script is a strategy. [Strategies](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) can simulate orders and trades across a dataset, enabling users to backtest and forward test their trading systems. They have many similar capabilities to indicators, while also providing the ability to analyze hypothetical trading performance in a dedicated tab.

The built-in [RSI Strategy](https://www.tradingview.com/support/solutions/43000645066-rsi-strategy/) script is an example of a simple strategy. The script simulates entering and exiting positions based on the RSI crossing the defined overbought and oversold levels. It displays trade markers directly on the chart and shows a detailed strategy report in a separate panel below the chart.
