---
title: "First indicator: Second version (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/primer/first-indicator
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use First indicator: Second version (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-primer-first-indicator.md
  - by-subject/pine-script-docs/general/pine-script-docs-primer-first-indicator-2.md
---

# First indicator

> Source: https://www.tradingview.com/pine-script-docs/primer/first-indicator · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use First indicator: Second version (cont. 2).

## Second version (cont. 2)

 This is where we call the [ta.macd()](https://www.tradingview.com/pine-script-reference/v6/#fun_ta%7Bdot%7Dmacd) built-in function to perform all the first version’s calculations in only one line. The function requires four parameters (the values enclosed in parentheses after the function name). It returns three values, unlike the other functions we’ve used so far that only returned one. For this reason, we need to enclose the list of three variables receiving the function’s result in square brackets (to form a [tuple](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md)) to the left of the = sign. Note that two of the values we pass to the function are the “input” variables containing the fast and slow lengths (fastInput and slowInput).

Lines 6 and 7: plot(macdLine, color = color.blue) and plot(signalLine, color = color.orange)

 The variable names we are plotting here have changed, but the lines still behave the same as in our first version.

Our second version of the script performs the same calculations as our first, but we’ve made the indicator more efficient as it now leverages Pine’s built-in capabilities and easily supports variable lengths for the MACD calculation. Therefore, we have successfully improved our Pine script.

## Next

We now recommend you go to the [Next Steps](by-subject/pine-script-docs/general/pine-script-docs-primer-next-steps.md) page.

[

Previous

#### First steps](/pine-script-docs/primer/first-steps)[

Next

#### Next steps](/pine-script-docs/primer/next-steps)

## On this page[

- The Pine Editor](#the-pine-editor)[
- First version](#first-version)[
- Second version](#second-version)[
- Next](#next)
