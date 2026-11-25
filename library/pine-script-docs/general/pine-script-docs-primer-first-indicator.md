---
title: "First indicator"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/primer/first-indicator
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use First indicator."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-primer-first-indicator-2.md
---

# First indicator

> Source: https://www.tradingview.com/pine-script-docs/primer/first-indicator · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use First indicator.

## The Pine Editor

The Pine Editor is where you will be working on your scripts. While you can use any text editor you want to write your Pine scripts, using the Pine Editor has many advantages:
- It highlights your code following Pine Script® syntax.
- It pops up syntax reminders when you hover over language constructs.
- It provides quick access to the Pine Script [Reference Manual](https://www.tradingview.com/pine-script-reference/v6/) popup when you select Ctrl or Cmd and a [built-in](by-subject/pine-script-docs/general/pine-script-docs-language-built-ins.md) Pine Script construct, and opens the [library](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md) publication page when doing the same with code imported from libraries.
- It provides an auto-complete feature that you can activate by selecting Ctrl+Space or Cmd+I, depending on your operating system.
- It makes the write/compile/run cycle more efficient because saving a new version of a script already loaded on the chart automatically compiles and executes it.

To open the Pine Editor, select the “Pine Editor” tab at the bottom of the TradingView chart.

## First version

Let’s create our first working Pine script, an implementation of the [MACD](https://www.tradingview.com/support/solutions/43000502344-macd-moving-average-convergence-divergence/) indicator:
1. Open the Pine Editor’s dropdown menu (the arrow at the top-left corner of the Pine Editor pane, beside the script name) and select “Create new/Indicator”.
1. Copy the example script code below by clicking the button on the top-right of the code widget.
1. Select all the code already in the editor and replace it with the example code.
1. Save the script by selecting the script name or using the keyboard shortcut Ctrl+S. Choose a name for the script (e.g., “MACD #1”). The script is saved in TradingView’s cloud servers, and is local to your account, meaning only you can see and use this version.
1. Select “Add to chart” in the Pine Editor’s menu bar. The MACD indicator appears in a separate pane under the chart.

```
//@version=6
indicator("MACD #1")
fast = 12
slow = 26
fastMA = ta.ema(close, fast)
slowMA = ta.ema(close, slow)
macd = fastMA - slowMA
signal = ta.ema(macd, 9)
plot(macd, color = color.blue)
plot(signal, color = color.orange)
```

Our first Pine script is now running on the chart, which should look like this:

Let’s look at our script’s code, line by line:

Line 1: //@version=6

 This is a [compiler annotation](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md) telling the compiler the script uses version 6 of Pine Script.

Line 2: indicator("MACD #1")

 Declares this script as an indicator, and defines the title of the script that appears on the chart as “MACD #1”.

Line 3: fast = 12

 Defines an integer variable fast as the length of the fast moving average.

Line 4: slow = 26

 Defines an integer variable slow as the length of the slow moving average.

Line 5: fastMA = ta.ema(close, fast)

## First version (cont. 1)

 Defines the variable fastMA, which holds the result of the EMA (Exponential Moving Average) calculated on the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) series, i.e., the closing price of bars, with a length equal to fast (12).

Line 6: slowMA = ta.ema(close, slow)

 Defines the variable slowMA, which holds the result of the EMA calculated on the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) series with a length equal to slow (26).

Line 7: macd = fastMA - slowMA

 Defines the variable macd as the difference between the two EMAs.

Line 8: signal = ta.ema(macd, 9)

 Defines the variable signal as a smoothed value of macd using the EMA algorithm with a length of 9.

Line 9: plot(macd, color = color.blue)

 Calls the [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) function to output the variable macd using a blue line.

Line 10: plot(signal, color = color.orange)

 Calls the [plot()](https://www.tradingview.com/pine-script-reference/v6/#fun_plot) function to output the variable signal using an orange line.
