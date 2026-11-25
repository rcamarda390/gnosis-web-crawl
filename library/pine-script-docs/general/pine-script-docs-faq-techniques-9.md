---
title: "Techniques: Can I merge two or more indicators into one?"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/techniques
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Techniques: Can I merge two or more indicators into one?."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques-8.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-techniques-10.md
---

# Techniques

> Source: https://www.tradingview.com/pine-script-docs/faq/techniques · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Techniques: Can I merge two or more indicators into one?.

## Can I merge two or more indicators into one?

It is possible to combine indicators, paying attention to the following points:
- Ensure that the scales that the indicators use are compatible, or re-scale them to be compatible. For example, combining a moving average indicator, designed to overlay the bar chart, with a volume bar indicator that’s meant for a separate indicator pane is unlikely to display as expected.
- Check that variable names do not overlap.
- Convert each script to the most recent version of Pine Script®, or at least the same version, before combining them.
- Ensure that there is only one version declaration and script declaration in the resulting script.

NoticeIf the individual indicators are large or computationally complex, programmers might encounter issues with one or more of Pine’s [limitations](by-subject/pine-script-docs/general/pine-script-docs-writing-limitations.md) when combining them into a single script.

## How can I rescale an indicator from one scale to another?

Rescaling an indicator from one scale to another means trying to ensure that the values display within a similar range to other values, from the same indicator or from the chart.

For example, consider a script that displays volume typically measuring in the millions of units, and also RSI, which ranges from zero to one hundred. If the script displays these values in the same pane, the volume is visible but the RSI will be so small as to be unreadable.

Where values are dissimilar like this, they must be rescaled or normalized:
- If the minimum and maximum possible values are known, or bounded, the values can be rescaled, that is, adjusted to a new range bounded by different maximum and minimum values. Each value differs in absolute terms, but retains the same relative proportion to other rescaled values.
- If the values are unbounded, meaning that either the maximum or minimum values, or both, are not known, they must instead be normalized. Normalizing means scaling the values relative to historical maximum and minimum values. Because the maximum and minimum historical values can change over time as the script runs on more historical and realtime bars, the new scale is dynamic and therefore the new values are not exactly proportional to each other.

The example script below uses a rescale() function to rescale RSI values, and a normalize() function to normalize [Commodity Channel Index (CCI)](https://www.tradingview.com/support/solutions/43000502001-commodity-channel-index-cci/) and [volume](https://www.tradingview.com/pine-script-reference/v6/#var_volume) values. Although normalizing is an imperfect solution, it is more complete than using [ta.lowest()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.lowest) and [ta.highest()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta.highest), because it uses the minimum and maximum values for the complete set of elapsed bars instead of a subset of fixed length.
