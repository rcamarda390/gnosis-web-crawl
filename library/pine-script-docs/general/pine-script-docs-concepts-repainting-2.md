---
title: "Repainting: Introduction (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/repainting
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Repainting: Introduction (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-repainting-3.md
---

# Repainting

> Source: https://www.tradingview.com/pine-script-docs/concepts/repainting · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Repainting: Introduction (cont. 2).

## Introduction (cont. 2)

- Potentially misleading: Scripts that plot values into the past, calculate results on realtime bars that one cannot replicate on historical bars, or relocate past events are potentially misleading. For example, Ichimoku, most scripts based on pivots, most strategies using calc_on_every_tick = true, scripts using [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) when it behaves differently on realtime bars, many scripts using [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip), many scripts using [timenow](https://www.tradingview.com/pine-script-reference/v6/#var_timenow), and some scripts that use barstate.* variables can exhibit misleading repainting behavior.
- Unacceptable: Scripts that leak future information into the past, strategies that execute on [non-standard charts](by-subject/pine-script-docs/general/pine-script-docs-concepts-non-standard-charts-data.md), and scripts using realtime intrabars to generate alerts or orders, are examples that can produce heavily misleading repainting behavior.
- Unavoidable: Revisions of the data feed from a provider and variations in the starting bar of the chart's history can cause repainting behavior that may be unavoidable in a script.

The first two types of repainting can be perfectly acceptable if:
1. You are aware of the behavior.
1. You can live with it, or
1. You can circumvent it.

It should now be clear that not all repainting behavior is wrong and requires avoiding at all costs. In many situations, some forms of repainting may be exactly what a script needs. What's important is to know when repainting behavior is not acceptable for one's needs. To avoid repainting that's not acceptable, it's important to understand how a tool works or how you should design the tools you build. If you [publish](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) scripts, ensure you mention any potentially misleading behavior along with the other limitations of your script in the publication's description.

## For script users

One can decide to use repainting indicators if they understand the behavior, and whether that behavior meets their analysis requirements. Don't be one of those newcomers who slap “repaint” sentences on published scripts in an attempt to discredit them, as doing so reveals a lack of foundational knowledge on the subject.

Simply asking whether a script repaints is relatively meaningless, given that there are forms of repainting behavior that are perfectly acceptable in a script. Therefore, such a question will not beget a meaningful answer. One should instead ask specific questions about a script's potential repainting behavior, such as:
- Does the script calculate/display in the same way on historical and realtime bars?
- Do alerts from the script wait for the end of a realtime bar before triggering?
- Do signal markers shown by the script wait for the end of a realtime bar before showing?
- Does the script plot/draw values into the past?
- Does the strategy use calc_on_every_tick = true?
- Do the script's [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) calls leak future information into the past on historical bars?

What's important is that you understand how the tools you use work, and whether their behavior is compatible with your objectives, repainting or not. As you will learn if you read this page, repainting is a complex matter. It has many faces and many causes. Even if you don't program in Pine Script®, this page will help you understand the array of causes that can lead to repainting, and hopefully enable more meaningful discussions with script authors.
