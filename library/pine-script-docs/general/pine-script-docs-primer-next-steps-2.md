---
title: "Next steps: Time series"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/primer/next-steps
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Next steps: Time series."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-primer-next-steps.md
  - by-subject/pine-script-docs/general/pine-script-docs-primer-next-steps-3.md
---

# Next steps

> Source: https://www.tradingview.com/pine-script-docs/primer/next-steps · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Next steps: Time series.

## Time series

The main data structure used in Pine Script is called a [time series](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md). Time series contain one value for each bar the script executes on, so they continuously expand as the script executes on more bars. Past values of the time series can be referenced using the history-referencing operator: [ [] ](https://www.tradingview.com/pine-script-reference/v6/#op_%5B%5D). close[1], for example, refers to the value of [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) on the bar preceding the one where the script is executing.

While this indexing mechanism may remind many programmers of arrays, a time series is different and thinking in terms of arrays will be detrimental to understanding this key Pine Script concept. A good comprehension of both the [execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) and [time series](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) is essential in understanding how Pine scripts work. If you have never worked with data organized in time series before, you will need practice to put them to work for you. Once you familiarize yourself with these key concepts, you will discover that by combining the use of time series with our built-in functions specifically designed to handle them efficiently, much can be accomplished in very few lines of code.

## Publishing scripts

TradingView is home to a large community of Pine Script programmers and millions of traders from all around the world. Once you become proficient enough in Pine Script, you can choose to share your scripts with other traders. Before doing so, please take the time to learn Pine Script well-enough to supply traders with an original and reliable tool. All publicly published scripts are analyzed by our team of moderators and must comply with our [Script Publishing Rules](https://www.tradingview.com/support/solutions/43000590599), which require them to be original and well-documented.

If you want to use Pine scripts for your own use, simply write them in the Pine Editor and add them to your chart from there; you don’t have to publish them to use them. If you want to share your scripts with just a few friends, you can publish them privately and send your friends the browser’s link to your private publication. See the page on [Publishing](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) for more information.

## Getting around the Pine Script documentation

While reading code from published scripts is no doubt useful, spending time in our documentation will be necessary to attain any degree of proficiency in Pine Script. Our two main sources of documentation on Pine Script are:
- This Pine Script [v6 User Manual](by-subject/pine-script-docs/general/pine-script-docs-welcome.md)
- Our Pine Script [v6 Reference Manual](https://www.tradingview.com/pine-script-reference/v6/)

The Pine Script [v6 User Manual](by-subject/pine-script-docs/general/pine-script-docs-welcome.md), which is located on its separate page and in English only.

The Pine Script [v6 Reference Manual](https://www.tradingview.com/pine-script-reference/v6/) documents what each language construct does. It is an essential tool for all Pine Script programmers; your life will be miserable if you try to write scripts of any reasonable complexity without consulting it. It exists in two formats: a separate page linked above, and the popup version. Access the popup version from the Pine Editor by either selecting Ctrl or Cmd and selecting a keyword, or by using the Editor’s “More/Reference Manual…” menu. The Reference Manual is translated into multiple languages.

There are six different versions of Pine Script released. Ensure the documentation you use corresponds to the Pine Script version you are coding with.
