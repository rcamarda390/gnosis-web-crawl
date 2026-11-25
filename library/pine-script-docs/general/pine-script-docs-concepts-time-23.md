---
title: "Time: ​syminfo.timezone​ (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: ​syminfo.timezone​ (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-22.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-24.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: ​syminfo.timezone​ (cont. 1).

## ​syminfo.timezone​ (cont. 1)

```
//@version=6
indicator("`syminfo.timezone` demo", overlay = true)

//@variable The symbol to request exchange time zone information for.
string symbolInput = input.symbol("NSE:BANKNIFTY", "Requested symbol")

//@variable A `table` object displaying the exchange time zone and the time of the script's execution.
var table t = table.new(position.bottom_right, 2, 3, color.yellow, border_color = color.black, border_width = 1)

//@variable The IANA identifier of the exchange time zone requested for the `symbolInput` symbol.
var string requestedTimezone = na

if barstate.islastconfirmedhistory
    // Retrieve the time zone of the user-specified symbol's exchange.
    requestedTimezone := request.security(symbolInput, "", syminfo.timezone, calc_bars_count = 2)
    // Initialize the `t` table's header cells.
    t.cell(0, 0, "Exchange prefix and time zone string", text_size = size.large)
    t.cell(1, 0, "Last execution date and time", text_size = size.large)
    t.cell(0, 1, syminfo.prefix(syminfo.tickerid) + " (" + syminfo.timezone + ")", text_size = size.large)
    t.cell(0, 2, syminfo.prefix(symbolInput) + " (" + requestedTimezone + ")", text_size = size.large)

if barstate.islast
    //@variable The formatting string for all `str.format_time()` calls.
    var string formatString = "HH:mm:ss 'on' MMM dd, YYYY"
    // Initialize table cells to display the formatted text.
    t.cell(1, 1, str.format_time(timenow, formatString), text_size = size.large)
    t.cell(1, 2, str.format_time(timenow, formatString, requestedTimezone), text_size = size.large)
```

## ​syminfo.timezone​ (cont. 2)

Note that:
- Pine scripts execute on realtime bars only when new updates occur in the data feed, and [timenow](https://www.tradingview.com/pine-script-reference/v6/#var_timenow) updates only on script executions. As such, when no realtime updates are available, the [timenow](https://www.tradingview.com/pine-script-reference/v6/#var_timenow) timestamp does not change. See [this section](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) above for more information.
- The default symbolInput value is "NSE:BANKNIFTY". NSE is in the “Asia/Kolkata” [time zone](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md), which is 9.5 hours ahead of the main symbol’s exchange time zone (“America/New_York”) at the time of the screenshot. Although the local time representations differ, both refer to the same absolute time that the [timenow](https://www.tradingview.com/pine-script-reference/v6/#var_timenow) timestamp represents.
- Pine v6 scripts use dynamic request.*() calls by default, which allows the script to call [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) dynamically inside the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure’s local scope. See the [Dynamic requests](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) section of the [Other timeframes and data](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) page to learn more.
