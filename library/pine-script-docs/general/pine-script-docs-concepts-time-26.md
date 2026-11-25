---
title: "Time: ​time()​ and ​time_close()​ functions (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: ​time()​ and ​time_close()​ functions (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-25.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-27.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: ​time()​ and ​time_close()​ functions (cont. 3).

## ​time()​ and ​time_close()​ functions (cont. 3)

Time-based charts have bars that open and close at predictable times, whereas the bars on [tick charts](https://www.tradingview.com/support/solutions/43000709225/) and all [non-standard charts](by-subject/pine-script-docs/general/pine-script-docs-concepts-non-standard-charts-data.md), excluding [Heikin Ashi](https://www.tradingview.com/support/solutions/43000619436/), open and close at irregular, unpredictable times. Consequently, [time_close()](https://www.tradingview.com/pine-script-reference/v6/#fun_time_close) cannot calculate the expected closing time of an open realtime bar on non-time-based charts, so it returns [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) on that bar. Similarly, the [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) function with a negative bar offset cannot accurately calculate the expected opening time of a future realtime bar on these charts. See the second example in [this section](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) above. That example script exhibits the same behavior on a price-based chart if it uses a time_close("") call instead of the [time_close](https://www.tradingview.com/pine-script-reference/v6/#var_time_close) variable.

On non-time-based charts, a new bar’s closing time is available in the realtime data feed once the bar closes. Therefore, [time_close()](https://www.tradingview.com/pine-script-reference/v6/#fun_time_close) can retrieve valid closing timestamps for confirmed realtime bars without needing to restart the script to load them historically. See the third example in [this section](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) above. Replacing the time_close[1] variable in the example script with a time_close("", 1) call achieves the same result to retrieve the closing time of the elapsed realtime bar.

## ​time()​ and ​time_close()​ functions (cont. 4)

Typical use cases for the [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) and [time_close()](https://www.tradingview.com/pine-script-reference/v6/#fun_time_close) functions include:
- Testing for bars that open or close in [specific sessions](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) defined by the session and timezone parameters.
- [Testing for changes](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) or measuring time differences on specified higher timeframes.
- [Calculating timestamps at bar offsets](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) on the script’s main timeframe, a specified timeframe, or both.

#### Testing for sessions

The [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) and [time_close()](https://www.tradingview.com/pine-script-reference/v6/#fun_time_close) functions’ session and timezone parameters define the [sessions](by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md) for which they can return non-na values. If a call to either function references a bar that opens/closes within the defined session in a given [time zone](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md), it returns a [UNIX timestamp](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) for that bar. Otherwise, it returns [na](https://www.tradingview.com/pine-script-reference/v6/#var_na). Programmers can pass the returned values to the [na()](https://www.tradingview.com/pine-script-reference/v6/#fun_na) function to identify which bars open or close within specified intervals, which is helpful for session-based calculations and logic.
