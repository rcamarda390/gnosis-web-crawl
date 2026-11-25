---
title: "Publishing scripts: Strategy report (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/publishing
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Publishing scripts: Strategy report (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-publishing-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-publishing-8.md
---

# Publishing scripts

> Source: https://www.tradingview.com/pine-script-docs/writing/publishing · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Publishing scripts: Strategy report (cont. 1).

## Strategy report (cont. 1)

To maintain realism when publishing strategies, follow these guidelines based on our [Script Publishing Rules](https://www.tradingview.com/support/solutions/43000590599-script-publishing-rules/):
- In the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement, choose an initial_capital argument representing realistic starting capital for the average trader in the market. Do not use an excessive value to exaggerate hypothetical returns.
- Specify commission_* and slippage arguments that approximate real-world commission and slippage amounts. We also recommend using margin_* arguments that reflect realistic [margin/leverage](https://www.tradingview.com/support/solutions/43000717375/) levels for the chart symbol’s exchange.
- Set the strategy’s order placement logic to risk sustainable capital in the simulated trades. In most real-world settings, risking more than 10% of equity on a single trade is not typically considered sustainable.
- Choose a dataset and default strategy configuration that produces a reasonable number of simulated trades, ideally 100 or more. A strategy report with significantly fewer trades, especially over a short duration, does not typically provide enough information to help traders gauge a strategy’s hypothetical performance.
- Ensure the strategy uses the default [properties](https://www.tradingview.com/support/solutions/43000628599-strategy-properties/) set in the [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) declaration statement, and explain these defaults in the [description](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md).
- Resolve any warnings shown in the strategy report before publishing the script.

## Title and description

After preparing the [source code](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md), [chart visuals](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md), and [strategy report](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) for a script publication, open the “Publish Script” window and draft a meaningful title and description to help users understand the script. First, confirm that the correct code is open in the Pine Editor, then select the “Publish…” button in the top-right corner.

The first page of the “Publish Script” window contains two text fields that cannot be empty:

The first field determines the publication’s title, which appears at the top of the script widget and page. TradingView also uses the specified title to determine the publication’s URL. By default, this field proposes the text from the title argument of the script’s declaration statement. It is typically best to use that title. However, some authors prefer to use different or modified titles.
