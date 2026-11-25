---
title: "Publishing scripts: Chart"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/publishing
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Publishing scripts: Chart."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-publishing-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-publishing-7.md
---

# Publishing scripts

> Source: https://www.tradingview.com/pine-script-docs/writing/publishing · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Publishing scripts: Chart.

## Chart

When an author publishes a script, the publication copies their current chart to showcase the visual outputs. If the author has drawings, images, or other scripts on their chart, the published chart also includes them. Therefore, before opening the “Publish script” window, confirm that the chart is clean and ready for publishing.

When preparing a chart for a script publication:
- The script must be active on the chart. If the script is not running on the current chart, open its source code in the Pine Editor and select “Add to chart” in the top-right corner.
- Ensure the chart contains only necessary visuals and is easy for users to understand. Remove any other scripts, drawings, or images unless using or demonstrating the script requires them. If the publication requires extra scripts or other visuals on the chart, explain their use in the [description](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md).
- The chart’s status line should show the current symbol and timeframe, and the script’s status line should show its name. These details help users understand what the displayed data represents. Enable the “Title/Titles” checkboxes in the “Status line” tab of the chart’s settings. If the text in the status lines is the same color as the chart’s background, change its color in the “Canvas” tab.
- The symbol’s price series and the script’s visual outputs should be visible on the chart. If the script is on the chart but hidden, select the “Show” icon in its status line to make it visible. If the symbol’s price series is invisible, select the “Show” option in the “More” menu of the chart’s status line.
- Show the script’s default behavior so that users know what to expect when they add it to their charts. If an instance of the script on the chart does not use the default settings, select “Reset settings” from the “Defaults” dropdown tab at the bottom of the script’s “Settings” menu.

## Chart (cont. 1)

- Do not use a non-standard chart ([Heikin Ashi](https://www.tradingview.com/support/solutions/43000619436), [Renko](https://www.tradingview.com/support/solutions/43000502284), [Line Break](https://www.tradingview.com/support/solutions/43000502273), [Kagi](https://www.tradingview.com/support/solutions/43000502272), [Point & Figure](https://www.tradingview.com/support/solutions/43000502276), or [Range](https://www.tradingview.com/support/solutions/43000474007)) if the script is a [strategy](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md), issues [alerts](by-subject/pine-script-docs/general/pine-script-docs-concepts-alerts.md), or displays trade signals of any kind in its outputs. The OHLC series on non-standard charts represent synthetic (calculated) prices, not real-world prices. Scripts that create alert conditions or simulate trades on these charts can mislead users and produce unrealistic results.

## Strategy report

[Strategies](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) simulate trades based on programmed rules, displaying their hypothetical performance results in a dedicated [strategy report](by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md) in the chart’s bottom panel. When an author publishes a strategy script, the script page uses that report’s results along with the strategy’s [properties](https://www.tradingview.com/support/solutions/43000628599-strategy-properties/) and chart’s configuration details to populate the publication’s “Strategy report” display.

Because traders often use a strategy script’s performance information to determine the potential viability of a trading system, programmers must verify that their scripts have realistic properties and results. Before publishing a strategy script, check the strategy report in the chart’s bottom panel to validate that everything appears as intended.
