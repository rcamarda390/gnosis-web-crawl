---
title: "Sessions: First and last bars"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/sessions
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Sessions: First and last bars."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions-10.md
---

# Sessions

> Source: https://www.tradingview.com/pine-script-docs/concepts/sessions · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Sessions: First and last bars.

## First and last bars

The following Boolean variables track whether the current bar is the first or last in different sessions:

|  Variable |  Description |
|  [session.isfirstbar](https://www.tradingview.com/pine-script-reference/v6/#var_session.isfirstbar) |  Is true if the current bar is the first bar of the day’s session, and false otherwise. If extended session information is used, it is only true on the first bar of the pre-market bars. Is true once for every session on the chart. |
|  [session.isfirstbar_regular](https://www.tradingview.com/pine-script-reference/v6/#var_session.isfirstbar_regular) |  Is true on the first regular session bar of the day, false otherwise. It is true only once per session. The result is the same whether extended session information is used or not. For futures, the “Electronic trading hours” session is the regular session. This variable is always false when the ticker is configured to use a subsession. |
|  [session.islastbar](https://www.tradingview.com/pine-script-reference/v6/#var_session.islastbar) |  Is true if the current bar is the last bar of the day’s session, and false otherwise. If extended session information is used, it is only true on the last bar of the post-market bars. |
|  [session.islastbar_regular](https://www.tradingview.com/pine-script-reference/v6/#var_session.islastbar_regular) |  Is true on the last regular session bar of the day, false otherwise. The result is the same whether extended session information is used or not. |

## First and last bars (cont. 1)

The [session.islastbar](https://www.tradingview.com/pine-script-reference/v6/#var_session.islastbar) and [session.islastbar_regular](https://www.tradingview.com/pine-script-reference/v6/#var_session.islastbar_regular) variables might not be true for any bar in a session if no price or volume updates occur during the time period of the last bar. This is more likely at lower timeframes for thinly traded symbols. In contrast, [session.isfirstbar](https://www.tradingview.com/pine-script-reference/v6/#var_session.isfirstbar) and [session.isfirstbar_regular](https://www.tradingview.com/pine-script-reference/v6/#var_session.isfirstbar_regular) are always true once for any session.

## Named session variables

Scripts can use the following “string” variables to work with named sessions. The [Retrieving named sessions](by-subject/pine-script-docs/general/pine-script-docs-concepts-sessions.md) section of this page discusses the use of these variables.

|  Variable |  Description |
|  [syminfo.session](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.session) |  Holds the current symbol’s session information. |
|  [session.regular](https://www.tradingview.com/pine-script-reference/v6/#const_session.regular) |  Represents the regular trading session. |
|  [session.extended](https://www.tradingview.com/pine-script-reference/v6/#const_session.extended) |  Represents the extended trading session. |

[

Previous

#### Repainting](/pine-script-docs/concepts/repainting)[

Next

#### Strategies](/pine-script-docs/concepts/strategies)

## On this page[

- Introduction](#introduction)[
- Time-based sessions](#time-based-sessions)[
- Creating time-based sessions](#creating-time-based-sessions)[
- Using time-based sessions](#using-time-based-sessions)[
- Named sessions](#named-sessions)[
- Retrieving named sessions](#retrieving-named-sessions)[
- Creating a session-specific ticker](#creating-a-session-specific-ticker)[
- Requesting data from session-specific tickers](#requesting-data-from-session-specific-tickers)[
- Session variables reference](#session-variables-reference)[
- Market states](#market-states)[
- First and last bars](#first-and-last-bars)[
- Named session variables](#named-session-variables)
