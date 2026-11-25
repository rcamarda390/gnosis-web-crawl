---
title: "Chart information: Session information (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/chart-information
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Chart information: Session information (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-7.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-9.md
---

# Chart information

> Source: https://www.tradingview.com/pine-script-docs/concepts/chart-information · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Chart information: Session information (cont. 3).

## Session information (cont. 3)

Additional variables in the session namespace hold “series bool” values that indicate the current [market state](by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md) or track the [first and last bars](by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md) in named sessions:
- [session.ismarket](https://www.tradingview.com/pine-script-reference/v6/#var_session.ismarket): Stores true if the current bar belongs to the regular (default) session, and false otherwise. The value is typically always true on timeframes higher than or equal to 1D.
- [session.ispremarket](https://www.tradingview.com/pine-script-reference/v6/#var_session.ispremarket): Stores true if the current bar is a pre-market bar, and false otherwise. The value is always false on timeframes higher than or equal to 1D.
- [session.ispostmarket](https://www.tradingview.com/pine-script-reference/v6/#var_session.ispostmarket): Stores true if the current bar is a post-market bar, and false otherwise. The value is always false on timeframes higher than or equal to 1D.
- [session.isfirstbar](https://www.tradingview.com/pine-script-reference/v6/#var_session.isfirstbar): Stores true if the current bar is the first bar of the daily session, and false otherwise. If the dataset uses only the regular session, the value is true on the first bar in that session. If the dataset uses extended sessions, the value is true on the first pre-market bar. If the dataset uses 24-hour sessions, the value is true on the first overnight bar.
- [session.isfirstbar_regular](https://www.tradingview.com/pine-script-reference/v6/#var_session.isfirstbar_regular): Stores true if the current bar is the first bar of the instrument’s regular session, and false otherwise, regardless of the dataset’s session settings.

## Session information (cont. 4)

- [session.islastbar](https://www.tradingview.com/pine-script-reference/v6/#var_session.islastbar): Stores true if the current bar is the last bar of the daily session, and false otherwise. If the dataset uses only regular trading hours, the value is true on the last bar in that session. If the dataset uses extended or overnight sessions, the value is true on the last post-market bar.
- [session.islastbar_regular](https://www.tradingview.com/pine-script-reference/v6/#var_session.islastbar_regular): Stores true if the current bar is the last bar in the instrument’s regular session, and false otherwise, regardless of the dataset’s session settings.

## Session information (cont. 5)

The following example demonstrates the behavior of these variables. The script below calculates and plots the total volume for each subsession on an intraday chart that includes extended or overnight sessions. The script declares four persistent variables to store the total volume for regular, pre-market, post-market, and overnight hours. Then, inside the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) structure, it uses [session.ismarket](https://www.tradingview.com/pine-script-reference/v6/#var_session.ismarket), [session.ispremarket](https://www.tradingview.com/pine-script-reference/v6/#var_session.ispremarket), and [session.ispostmarket](https://www.tradingview.com/pine-script-reference/v6/#var_session.ispostmarket) as conditions for resetting or incrementing the value of each variable based on the current session state. The script also uses one of the session.isfirstbar* or session.islastbar* variables, depending on the selected inputs, as a condition to color the background of specific session bars. Additionally, the script checks the value of the [syminfo.session](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.session) variable to confirm that these calculations are compatible with the chart. It raises a custom runtime error if the value is not "extended" or "24h", indicating that the chart is day-based or does not use the “Extended” or “24 hour” session setting:
