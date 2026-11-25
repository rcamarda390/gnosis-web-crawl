---
title: "Sessions"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/sessions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Sessions."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions-2.md
---

# Sessions

> Source: https://www.tradingview.com/pine-script-docs/concepts/sessions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Sessions.

## Introduction

Exchanges define a session for every symbol, which represents the times of day and days of the week in which the symbol can be traded. Exchanges might also define sessions other than the default one, which are called subsessions. Subsessions can be shorter or longer than the default session. If different sessions are available for a symbol, users can switch between them either from the “Sessions” controls in the bottom-right corner of the chart or from the chart’s “Settings/Symbol/Session” menu.

Programmers can use built-in functions and variables to define custom sessions, determine whether bars belong to specific sessions, retrieve data from named subsessions, and access session-related market states.

## Time-based sessions

A script can define a custom session by encoding the start time, end time, and, optionally, days of the week of the session into a session string. Scripts often [use time-based session strings](by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md) to check whether a bar belongs to certain time period.

## Creating time-based sessions

Time-based session strings have the following syntax:

```

<time_period>:<days>
```

Where:
-

<time_period> specifies the session’s start and end times in "HHmm-HHmm" format, where "HH" represents the hour in 24-hour format ("00" to "23") and "mm" represents the minute ("00" to "59") – for example, "1700" for 5PM. A comma can separate multiple time periods to specify combinations of discrete periods for the session, e.g., "0800-0900,1230-1630".
-

<days> specifies the days of the week that the session applies to, using a set of digits from 1 to 7 to represent each day. The digits use "1" to represent Sunday, and count up through the week, ending with "7" to represent Saturday. "0" is not a valid day. If unspecified, the session applies every day.

The following table shows some examples of session strings:

|  Example |  Description |
|  "0000-0000:1234567" |  The normal format for a 7-day, 24-hour session beginning at midnight. |
|  "0000-0000" |  Equivalent to the previous example, because the default days are "1234567". |
|  "0000-0000:23456" |  A 24-hour session beginning at midnight, but only Monday to Friday. |
|  "2000-1630:1234567" |  An overnight session that begins at 20:00 and ends at 16:30 the next day. It applies on all days of the week. |
|  "0930-1700:146" |  A session that begins at 9:30 and ends at 17:00 on Sundays (1), Wednesdays (4), and Fridays (6). |
|  "1700-1700:23456" |  An overnight session. The Monday session starts Sunday at 17:00 and ends Monday at 17:00. It applies Monday through Friday. |
|  "1000-1001:26" |  An unusual session that lasts only one minute on Mondays (2) and Fridays (6). |
|  "0900-1600,1700-2000" |  A session that begins at 9:00, breaks from 16:00 to 17:00, and continues until 20:00. Applies to every day of the week. |

Note that a special format exists to represent a 7-day, 24-hour session beginning at midnight: "24x7" – this session string is equivalent to the first two examples in the table above.
