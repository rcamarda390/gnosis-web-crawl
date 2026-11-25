---
title: "Declaration statements: ​title​ and ​shorttitle​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/declaration-statements
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Declaration statements: ​title​ and ​shorttitle​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-declaration-statements-4.md
---

# Declaration statements

> Source: https://www.tradingview.com/pine-script-docs/language/declaration-statements · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Declaration statements: ​title​ and ​shorttitle​.

## ​title​ and ​shorttitle​

The required title parameter defines the script’s main title. The script displays the specified “string” title in all possible chart locations by default. Additionally, the “Publish script” window automatically suggests using that title for a [script publication](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md).

NoteIf the title argument is an empty string, the script uses “Study” as its main title on the chart, and the “Publish script” window does not suggest a publication title.

The optional shorttitle parameter defines a short display title for the script. If the declaration statement includes a shorttitle argument that is not an empty string, the string’s text appears instead of the main title in multiple chart locations, including:
- The script’s status line on the chart.
- The chart’s object tree and data window.
- The script’s “Settings” window.
- The “Condition” section of the “Create alert” dialog box.
- The listed alerts and logs for the script in the “Alerts” pane.
- The [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) pane.

NoteThese parameters are not related to the name that the user assigns when saving or renaming a script project using the menu options in the Pine Editor. The text assigned from those options defines the name that the user searches in their personal library to open the script in the editor, add the script to the chart, or run the script in the [Pine Screener](https://www.tradingview.com/support/solutions/43000742436-tradingview-pine-screener-key-features-and-requirements/).

## ​title​ and ​shorttitle​ (cont. 1)

The example script below plots an [Exponential Moving Average (EMA)](https://www.tradingview.com/support/solutions/43000592270-exponential-moving-average/) for a selected source series and length. The declaration statement sets the script’s main title to "Exponential Moving Average indicator". However, because the declaration statement also includes the argument shorttitle = "EMA", the script’s status line and the data window display “EMA” instead of the main title. Hovering over the short title in the status line reveals a tooltip containing the script’s main title:

```
//@version=6
indicator("Exponential Moving Average indicator", shorttitle = "EMA")

//@variable The source series for which to calculate the EMA.
float sourceInput = input.source(ohlc4, "Source")
//@variable The length value for the EMA's smoothing factor.
int lengthInput = input.int(20, "Length", minval = 1)

// Calculate the EMA for the specified series and length, and plot the result as a color-coded line.
float ema = ta.ema(sourceInput, lengthInput)
plot(ema, "EMA", ema > ema[1] ? color.green : color.red, 3)
```

TipThe shorttitle parameter is intended for creating an abbreviated display title for a script. As such, the compiler raises a warning if the specified string contains more characters than the recommended limit. If you encounter the warning, we recommend reducing the string’s length. If you want the script to display a longer title, specify that title in the title argument and remove the shorttitle argument.
