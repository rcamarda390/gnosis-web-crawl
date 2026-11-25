---
title: "Time: ​time()​ and ​time_close()​ functions (cont. 7)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/time
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Time: ​time()​ and ​time_close()​ functions (cont. 7)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-27.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-time-29.md
---

# Time

> Source: https://www.tradingview.com/pine-script-docs/concepts/time · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Time: ​time()​ and ​time_close()​ functions (cont. 7).

## ​time()​ and ​time_close()​ functions (cont. 7)

This example demonstrates how the timezone parameter affects the session parameter in a [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) function call. The script calculates an opensInSession condition that uses a [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) call with arguments based on [inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md). The [session input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) for the session argument includes four preset options: "0000-0400", "0930-1400", "1300-1700", and "1700-2100". The [string input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) that defines the timezone argument includes four IANA time zone options representing different offsets from UTC: "America/Vancouver" (UTC-7/-8), "America/New_York" (UTC-4/-5), "Asia/Dubai" (UTC+4), and "Austrailia/Sydney" (UTC+10/+11).

For any chosen sessionInput value, changing the timezoneInput value changes the specified session’s time zone. The script highlights different bars with each time zone choice because, unlike [UNIX timestamps](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md), the absolute times that local hour and minute values correspond to varies across time zones:

## ​time()​ and ​time_close()​ functions (cont. 8)

```
//@version=6
indicator("Testing session time zones demo", overlay = true)

//@variable The timeframe of the analyzed bars.
string timeframeInput = input.timeframe("60", "Timeframe")
//@variable The session to check. Features four interval options.
string sessionInput = input.session("1300-1700", "Session", ["0000-0400", "0930-1400", "1300-1700", "1700-2100"])
//@variable An IANA identifier representing the time zone of the `sessionInput`. Fetures four preset options.
string timezoneInput = input.string("America/New_York", "Time zone",
     ["America/Vancouver", "America/New_York", "Asia/Dubai", "Australia/Sydney"]
 )

//@variable Is `true` if a `timeframeInput` bar opens within the `sessionInput` session in the `timezoneInput` time zone.
//          The condition detects the session on different bars, depending on the chosesn time zone, because identical
//          local times in different time zones refer to different absolute points in UNIX time.
bool opensInSession = not na(time(timeframeInput, sessionInput, timezoneInput))

// Highlight the background when `opensInSession` is `true`.
bgcolor(opensInSession ? color.rgb(33, 149, 243, 80) : na, title = "Open in session highlight")
```

Note that:
- This script uses IANA notation for all [time zone strings](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) because it is the recommended format. Using an IANA identifier allows the [time()](https://www.tradingview.com/pine-script-reference/v6/#fun_time) call to automatically adjust the session’s UTC offset based on a region’s local time policies, such as daylight saving time.

#### Testing for changes in higher timeframes
