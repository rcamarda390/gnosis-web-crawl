---
title: "To Pine Script® version 5: Renamed functions and parameters (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-5
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use To Pine Script® version 5: Renamed functions and parameters (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-5-7.md
---

# To Pine Script® version 5

> Source: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-5 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use To Pine Script® version 5: Renamed functions and parameters (cont. 2).

## Renamed functions and parameters (cont. 2)

| v4 | v5 |
| financial() | request.financial() |
| quandl() | request.quandl() |
| security(<...>, resolution, <...>) | request.security(<...>, timeframe, <...>) |
| splits() | request.splits() |
| dividends() | request.dividends() |
| earnings() | request.earnings() |

#### ​“ticker” namespace for functions that help create tickers

| v4 | v5 |
| heikinashi() | ticker.heikinashi() |
| kagi() | ticker.kagi() |
| linebreak() | ticker.linebreak() |
| pointfigure() | ticker.pointfigure() |
| renko() | ticker.renko() |
| tickerid() | ticker.new() |

#### ​“str” namespace for functions that manipulate strings

| v4 | v5 |
| tostring(x, y) | str.tostring(value, format) |
| tonumber(x) | str.tonumber(string) |

 [

Previous

####   To Pine Script® version 6  ](/pine-script-docs/migration-guides/to-pine-version-6) [

Next

####  To Pine Script® version 4   ](/pine-script-docs/migration-guides/to-pine-version-4)

## On this page[

- Introduction](#introduction)[
- v4 to v5 converter](#v4-to-v5-converter)[
- Renamed functions and variables](#renamed-functions-and-variables)[
- Renamed function parameters](#renamed-function-parameters)[
- Removed an rsi() overload](#removed-an-rsi-overload)[
- Reserved keywords](#reserved-keywords)[
- Removed iff() and offset()](#removed-iff-and-offset)[
- Split of input() into several functions](#split-of-input-into-several-functions)[
- Some function parameters now require built-in arguments](#some-function-parameters-now-require-built-in-arguments)[
- Deprecated the transp parameter](#deprecated-the-transp-parameter)[
- Changed the default session days for time() and time_close()](#changed-the-default-session-days-for-time-and-time_close)[
- strategy.exit() now must do something](#strategyexit-now-must-do-something)[
- Common script conversion errors](#common-script-conversion-errors)[
- Invalid argument ‘style’/‘linestyle’ in ‘plot’/‘hline’ call](#invalid-argument-stylelinestyle-in-plothline-call)[
- Undeclared identifier ‘input.%input_name%’](#undeclared-identifier-inputinput_name)[
- Invalid argument ‘when’ in ‘strategy.close’ call](#invalid-argument-when-in-strategyclose-call)[
- Cannot call ‘input.int’ with argument ‘minval’=‘%value%‘. An argument of ‘literal float’ type was used but a ‘const int’ is expected](#cannot-call-inputint-with-argument-minvalvalue-an-argument-of-literal-float-type-was-used-but-a-const-int-is-expected)[
- All variable, function, and parameter name changes](#all-variable-function-and-parameter-name-changes)[
- Removed functions and variables](#removed-functions-and-variables)[
- Renamed functions and parameters](#renamed-functions-and-parameters)[
- No namespace change](#no-namespace-change)[
- ​“ta” namespace for technical analysis functions and variables](#ta-namespace-for-technical-analysis-functions-and-variables)[

## On this page[ (cont. 1)

- ​“math” namespace for math-related functions and variables](#math-namespace-for-math-related-functions-and-variables)[
- ​“request” namespace for functions that request external data](#request-namespace-for-functions-that-request-external-data)[
- ​“ticker” namespace for functions that help create tickers](#ticker-namespace-for-functions-that-help-create-tickers)[
- ​“str” namespace for functions that manipulate strings](#str-namespace-for-functions-that-manipulate-strings)
