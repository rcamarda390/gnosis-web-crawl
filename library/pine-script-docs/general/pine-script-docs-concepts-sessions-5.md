---
title: "Sessions: Using time-based sessions (cont. 6)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/sessions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Sessions: Using time-based sessions (cont. 6)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions-4.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions-6.md
---

# Sessions

> Source: https://www.tradingview.com/pine-script-docs/concepts/sessions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Sessions: Using time-based sessions (cont. 6).

## Using time-based sessions (cont. 6)

Note that:
- We use [barstate.islast](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.islast) to avoid unnecessary historical calculations, because we want to highlight only the current session.
- The script supplies a negative integer -i as the argument to the bars_back parameter to return the closing times for future bars.
- We use the break keyword to exit the [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop as soon as we reach the end of the session. To learn more about this keyword, see the [Keywords and return expressions](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) section of the [Loops](by-subject/pine-script-docs/general/pine-script-docs-language-loops.md) page.
- The sessionInput end time must be within the trading period of the symbol on the chart in order for the script to display the label.
- For an extended example of using this technique to visually identify sessions, see the [How can I make an entire custom session visible?](by-subject/pine-script-docs/general/pine-script-docs-faq-times-dates-and-sessions.md) entry in the [Times, dates, and sessions FAQ](by-subject/pine-script-docs/general/pine-script-docs-faq-times-dates-and-sessions.md).

## Named sessions

Exchanges often define named subsessions. These sessions can differ from the default session in one or more ways:
- They can include extended hours data, for example, pre-market and post-market trades.
- They can separate longer electronic trading sessions from shorter regular trading sessions, which is common in some futures markets.
- They can define some other periods of interest.

Traders can use named sessions to focus on trading periods with greater volume, or for other regional or timing purposes. A script can use named sessions to retrieve data from a different session than that of the chart, or to maintain the session that the script uses for its calculations even if the user changes the chart session.

To use data from a named session, first identify the exact name of the session, then [create a modified ticker](by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md) that uses that session, and finally [request data](by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md) from that ticker. The sections below discuss these steps in more detail.

## Retrieving named sessions

Unlike custom [time-based session](by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md) strings, which are user-defined, session names are fixed. Scripts can retrieve the active session’s name automatically. Programmers can also supply predefined session names in the code.

The following example script retrieves the name of the active session from the current chart using [syminfo.session](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.session) and displays it in a [table](by-subject/pine-script-docs/general/pine-script-docs-visuals-tables.md). The example chart below shows the script running on an hourly chart of the US stock “NASDAQ:AAPL”. We selected “Extended trading hours” from this chart’s “Sessions” menu (shown in the bottom-right corner of the image), so the session string displayed in the table is "extended":

```
//@version=6
indicator("Display active session name", overlay = true)

if barstate.islast
    //@variable A table that displays the name of the active session on the current chart.
    table sessionTable = table.new(position = position.top_right, columns = 2, rows = 1, border_width = 1)
    sessionTable.cell(column = 0, row = 0, text = "Active session:", text_color = color.white,
      bgcolor = color.green, text_size = size.large)
    sessionTable.cell(column = 1, row = 0, text_font_family = font.family_monospace,
      text = syminfo.session, text_color = color.white, bgcolor = color.green, text_size = size.large)
```

If we select “Regular trading hours” from the chart settings, the script displays the session string "regular".
