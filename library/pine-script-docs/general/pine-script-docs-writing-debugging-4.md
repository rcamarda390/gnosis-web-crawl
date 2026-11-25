---
title: "Debugging: Creating logs (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/debugging
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Debugging: Creating logs (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-5.md
---

# Debugging

> Source: https://www.tradingview.com/pine-script-docs/writing/debugging · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Debugging: Creating logs (cont. 1).

## Creating logs (cont. 1)

```
//@version=6
indicator("Logging levels demo", overlay = true)

// Display logs with all three logging levels in the Pine Logs pane on the first bar.
if barstate.isfirst
    log.info("This is an 'info' message.")
    log.warning("This is a 'warning' message.")
    log.error("This is an 'error' message.")
```

Note that:
- The Pine Logs pane can filter messages by their logging level using the menu accessible from the rightmost icon above the logs. See the [Filtering logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) section to learn more.

Scripts can generate logs at any point during their executions, allowing programmers to track information from historical bars, and monitor script behaviors on open realtime bars.

During historical executions, scripts log a new message once for each log.*() call on any bar. During realtime executions, scripts can call the log.*() functions to log messages for any available tick, regardless of whether the bar is confirmed. The logs created on realtime ticks are not subject to [rollback](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md). All logs remain available in the Pine Logs pane until the script restarts.

The example script below calculates the average ratio of each bar’s close - open value to its high - low range. When the range is nonzero, the script prints the values of the calculation’s variables in the Pine Logs pane using [log.info()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.info) if the bar is confirmed or [log.warning()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.warning) if the bar is still open (unconfirmed). If the bar’s range is zero, making the calculated ratio undefined, the script logs an “error” message using [log.error()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.error):

## Creating logs (cont. 2)

```
//@version=6
indicator("Historical and realtime logs demo", "Average bar ratio")

//@variable The current bar's change from the `open` to `close`.
float numerator = close - open
//@variable The current bar's `low` to `high` range.
float denominator = high - low
//@variable The ratio of the bar's open-to-close change to its full range.
float ratio = numerator / denominator
//@variable The average `ratio` over 10 *non-na* values.
float average = ta.sma(ratio, 10)

// Plot the `average`.
plot(average, "average", color.purple, 3)

if barstate.isconfirmed
    switch denominator
        // Log an "error" message when the `denominator` is 0.
        0.0 => log.error("Division by 0 on confirmed bar!\nBar excluded from the average.")
        // Otherwise, log an "info" message containing a formatted representation of the variables' confirmed values.
        => log.info(
            "Values (Confirmed):\nnumerator: {0,number,#.########}\ndenominator: {1,number,#.########}"
            + "\nratio: {2,number,#.########}\naverage: {3,number,#.########}",
            numerator, denominator, ratio, average
        )
else
    switch denominator
        // Log an "error" message for the unconfirmed bar when the `denominator` is 0.
        0.0 => log.error("Division by 0 on unconfirmed bar!")
        // Otherwise, log a "warning" message containing a formatted representation of the unconfirmed values.
        => log.warning(
            "Values (unconfirmed):\nnumerator: {0,number,#.########}\ndenominator: {1,number,#.########}"
            + "\nratio: {2,number,#.########}\naverage: {3,number,#.########}",
            numerator, denominator, ratio, average
        )
```
