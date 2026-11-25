---
title: "Built-ins"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/built-ins
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Built-ins."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-built-ins-2.md
---

# Built-ins

> Source: https://www.tradingview.com/pine-script-docs/language/built-ins · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Built-ins.

## Introduction

Pine Script® has hundreds of built-in variables and functions. They provide your scripts with valuable information and make calculations for you, dispensing you from coding them. The better you know the built-ins, the more you will be able to do with your Pine scripts.

On this page, we present an overview of some of Pine’s built-in variables and functions. They will be covered in more detail in the pages of this manual covering specific themes.

All built-in variables and functions are defined in the Pine Script [v6 Reference Manual](https://www.tradingview.com/pine-script-reference/v6/). It is called a “Reference Manual” because it is the definitive reference on the Pine Script language. It is an essential tool that will accompany you anytime you code in Pine, whether you are a beginner or an expert. If you are learning your first programming language, make the [Reference Manual](https://www.tradingview.com/pine-script-reference/v6/) your friend. Ignoring it will make your programming experience with Pine Script difficult and frustrating — as it would with any other programming language.

Variables and functions in the same family share the same namespace, which is a prefix to the function's name. The [ta.sma()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.sma) function, for example, is in the ta namespace, which stands for “technical analysis”. A namespace can contain both variables and functions.

## Introduction (cont. 1)

Some variables have function versions as well, e.g.:
- The [ta.tr](https://www.tradingview.com/pine-script-reference/v6/#var_ta.tr) variable returns the “True Range” of the current bar. The [ta.tr(true)](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.tr) function call also returns the “True Range”, but when the previous [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) value which is normally needed to calculate it is [na](https://www.tradingview.com/pine-script-reference/v6/#var_na), it calculates using high - low instead.
- The [time](https://www.tradingview.com/pine-script-reference/v6/#var_time) variable gives the time at the [open](https://www.tradingview.com/pine-script-reference/v6/#var_open) of the current bar. The [time(timeframe)](https://www.tradingview.com/pine-script-reference/v6/#fun_time) function returns the time of the bar's [open](https://www.tradingview.com/pine-script-reference/v6/#var_open) from the timeframe specified, even if the chart's timeframe is different. The [time(timeframe, session)](https://www.tradingview.com/pine-script-reference/v6/#fun_time) function returns the time of the bar's [open](https://www.tradingview.com/pine-script-reference/v6/#var_open) from the timeframe specified, but only if it is within the session time. The [time(timeframe, session, timezone)](https://www.tradingview.com/pine-script-reference/v6/#fun_time) function returns the time of the bar's [open](https://www.tradingview.com/pine-script-reference/v6/#var_open) from the timeframe specified, but only if it is within the session time in the specified timezone.

## Built-in variables

Built-in variables exist for different purposes. These are a few examples:
- Price- and volume-related variables: [open](https://www.tradingview.com/pine-script-reference/v6/#var_open), [high](https://www.tradingview.com/pine-script-reference/v6/#var_high), [low](https://www.tradingview.com/pine-script-reference/v6/#var_low), [close](https://www.tradingview.com/pine-script-reference/v6/#var_close), [hl2](https://www.tradingview.com/pine-script-reference/v6/#var_hl2), [hlc3](https://www.tradingview.com/pine-script-reference/v6/#var_hlc3), [ohlc4](https://www.tradingview.com/pine-script-reference/v6/#var_ohlc4), and [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume).
