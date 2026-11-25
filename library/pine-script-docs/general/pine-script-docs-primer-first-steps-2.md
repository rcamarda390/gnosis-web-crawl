---
title: "First steps: Browsing community scripts"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/primer/first-steps
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use First steps: Browsing community scripts."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-primer-first-steps.md
  - by-subject/pine-script-docs/general/pine-script-docs-primer-first-steps-3.md
---

# First steps

> Source: https://www.tradingview.com/pine-script-docs/primer/first-steps · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use First steps: Browsing community scripts.

## Browsing community scripts

To access the [Community scripts](https://www.tradingview.com/scripts/) feed from [TradingView’s homepage](https://www.tradingview.com/), select “Indicators and strategies” from the “Community” menu:

You can also search for scripts using the homepage’s “Search” field, and filter scripts using different criteria. See this Help Center page explaining the [different types of scripts](https://www.tradingview.com/support/solutions/43000558522) that are available.

The scripts feed generates script widgets, which show the title and author of each [publication](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) with a preview of the published chart and description. Clicking on a widget opens the script page, which shows the publication’s complete description, an enlarged chart, and any additional release notes. Users can boost, favorite, share, and comment on publications. If it is an [open-source](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) script, the source code is also available on the script page.

When you find an interesting script in the Community scripts, follow the instructions in the Help Center to [load it on your chart](https://www.tradingview.com/support/solutions/43000555216).

## Changing script settings

Once a script is loaded on the chart, you can double-click on its name or hover over the name and press the “Settings” button to bring up its “Settings/Inputs” tab:

The “Inputs” tab allows you to change the settings which the script's author has decided to make editable. You can configure some of the script's visuals using the “Style” tab of the same dialog box, and which timeframes the script should appear on using the “Visibility” tab.

Other settings are available to all scripts from the buttons that appear to the right of its name when you mouse over it, and from the “More” menu (the three dots):

## Reading scripts

Reading code written by good programmers is the best way to develop your understanding of the language. This is as true for Pine Script as it is for all other programming languages. Finding good open-source Pine Script code is relatively easy. These are reliable sources of code written by good programmers on TradingView:
- The TradingView built-in indicators
- Scripts selected as [Editors’ Picks](https://www.tradingview.com/scripts/editors-picks/)
- Scripts by the [authors the PineCoders account follows](https://www.tradingview.com/u/PineCoders/#following-people)
- Many scripts by authors with high reputations and [open-source](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) publications

Reading code from [Community scripts](https://www.tradingview.com/scripts/) is easy; if there is no grey or red “lock” icon in the upper-right corner of the script widget, then the script is open-source. By opening the script page, you can read its full source code.

To see the code of a TradingView built-in indicator, load the indicator on your chart, then hover over its name and select the “Source code” curly braces icon (if you don’t see it, it’s because the indicator’s source is unavailable). When you click on the {} icon, the Pine Editor opens below the chart and displays the script’s code. If you want to edit the script, you must first select the “Create a working copy” button. You will then be able to modify and save the code. Because the working copy is a different version of the script, you need to use the Editor’s “Add to chart” button to add that new copy to the chart.

For example, this image shows the Pine Editor, where we selected to view the source code from the “Bollinger Bands” indicator on our chart. Initially, the script is read-only, as indicated by the orange warning text:

You can also open editable versions of the TradingView built-in scripts from the Pine Editor by using the “Create new” > “Built-in…” menu selection:
