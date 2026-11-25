---
title: "Chart information: Session information (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/chart-information
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Chart information: Session information (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-8.md
---

# Chart information

> Source: https://www.tradingview.com/pine-script-docs/concepts/chart-information · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Chart information: Session information (cont. 1).

## Session information (cont. 1)

Scripts can access the [named session](by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md) for the current chart’s dataset by using the [syminfo.session](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.session) variable. The variable holds a “simple string” value representing the session’s name. In most cases, the string matches the value of either of the following session.* constants by default:
- [session.regular](https://www.tradingview.com/pine-script-reference/v6/#const_session.regular): Stores the string for the instrument’s default trading session ("regular"). The default session varies with the instrument. For instance, on the charts for US equities, the string typically corresponds to regular trading hours (RTH). By contrast, on the charts for several futures contracts, it corresponds to electronic trading hours (ETH), because ETH is enabled by default. On timeframes higher than or equal to 1D, the values of [syminfo.session](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.session) and [session.regular](https://www.tradingview.com/pine-script-reference/v6/#const_session.regular) are always equal.
- [session.extended](https://www.tradingview.com/pine-script-reference/v6/#const_session.extended): Stores the string for the instrument’s extended session ("extended"), which includes data from pre- and post-market hours. Outside data requests, the [syminfo.session](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.session) variable holds this string only if the chart includes the option for extended sessions and the user selects that option in the chart’s “Session” settings.

## Session information (cont. 2)

The [syminfo.session](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.session) variable can also hold other unique strings for specific subsessions defined by the exchange or data provider. For instance, the value is "us_regular" on a CME futures chart that uses the RTH session, and "24h" on an equities chart that includes overnight (24-hour) sessions. Refer to the [Retrieving named sessions](by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md) section of the [Sessions](by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md) page to learn more about named session strings.

Programmers can use the string from this variable to create session-specific logic in their scripts, or pass the string to the session parameter of the [ticker.new()](https://www.tradingview.com/pine-script-reference/v6/#fun_ticker.new) or [ticker.modify()](https://www.tradingview.com/pine-script-reference/v6/#fun_ticker.modify) functions to create ticker identifiers for requesting data using the same session as the chart. See the [Custom contexts](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) section of the [Other timeframes and data](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) page for more information about these ticker.*() functions.
