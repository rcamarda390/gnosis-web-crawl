---
title: "Release notes: July-August 2019"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: July-August 2019."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-43.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-45.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: July-August 2019.

## July-August 2019

New variables added:
- timeframe.isseconds returns true when current resolution is in seconds
- timeframe.isminutes returns true when current resolution is in minutes
- time_close returns the current bar's close time

The behavior of some functions, variables and operators has changed:
-

The time variable returns the correct open time of the bar for more special cases than before
-

An optional seconds parameter of the timestamp() function allows you to set the time to within seconds
-

security() function:
  -

Added the possibility of requesting resolutions in seconds:

1, 5, 15, 30 seconds (chart resolution should be less than or equal to the requested resolution)
  -

Reduced the maximum value that can be requested in some of the other resolutions:

from 1 to 1440 minutes

from 1 to 365 days

from 1 to 52 weeks

from 1 to 12 months
-

Changes to the evaluation of ternary operator branches:

In Pine Script v3, during the execution of a ternary operator, both its branches are calculated, so when this script is added to the chart, a long position is opened, even if the long() function is not called:

## July-August 2019 (cont. 1)

```
//@version=3
strategy(title = "My Strategy")
long() =>
    strategy.entry("long", true, 1, when = open > high[1])
    1
c = 0
c := true ? 1 : long()
plot(c)

Pine Script v4 contains built-in functions with side effects ( ``line.new`` and ``label.new`` ). If calls to these functions are present in both branches of a ternary operator, both function calls would be executed following v3 conventions. Thus, in Pine Script v4, only the branch corresponding to the evaluated condition is calculated. While this provides a viable solution in some cases, it will modify the behavior of scripts which depended on the fact that both branches of a ternary were evaluated. The solution is to pre-evaluate expressions prior to the ternary operator. The conversion utility takes this requirement into account when converting scripts from v3 to v4, so that script behavior will be identical in v3 and v4.
```

## June 2019

- Support for drawing objects. Added label and line drawings
- var keyword for one time variable initialization
- Type system improvements:
  - series string data type
  - functions for explicit type casting
  - syntax for explicit variable type declaration
  - new input type forms
- Renaming of built-ins and a version 3 to 4 converter utility
- max_bars_back function to control series variables internal history buffer sizes
- Pine Script documentation versioning

## 2018

### October 2018
- To increase the number of indicators available to the whole community, Invite-Only scripts can now be published by Premium users only.

### April 2018
- Improved the Strategy Tester by reworking the Maximum Drawdown calculation formula.

## August 2017

- With the new argument show_last in the plot-type functions, you can restrict the number of bars that the plot is displayed on.

## June 2017

- A major script publishing improvement: it is now possible to update your script without publishing a new one via the Update button in the publishing dialog.

## May 2017

- Expanded the type system by adding a new type of constants that can be calculated during compilation.

## April 2017

- Expanded the keyword argument functionality: it is now possible to use keyword arguments in all built-in functions.
- A new barstate.isconfirmed variable has been added to the list of variables that return bar status. It lets you create indicators that are calculated based on the closed bars only.
- The options argument for the input() function creates an input with a set of options defined by the script's author.
