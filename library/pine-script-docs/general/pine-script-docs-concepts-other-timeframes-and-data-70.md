---
title: "Other timeframes and data: ​request.footprint()​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Other timeframes and data: ​request.footprint()​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-69.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data-71.md
---

# Other timeframes and data

> Source: https://www.tradingview.com/pine-script-docs/concepts/other-timeframes-and-data · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Other timeframes and data: ​request.footprint()​.

## ​request.footprint()​

The [request.footprint()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.footprint) function enables scripts to retrieve [volume footprint](https://www.tradingview.com/support/solutions/43000726164-volume-footprint-charts-a-complete-guide/) data for the bars in the datasets on which they run. For a given bar, a volume footprint categorizes volume values from lower timeframes as “buy” (upward) or “sell” (downward) based on intrabar price action, then collects the categorized volume data into equally sized rows that cover the bar’s price range. Programmers can use retrieved footprint data to inspect the distribution of “buy”, “sell”, and total volume across the rows for a bar’s range, identify a bar’s Point of Control (POC) and other significant price levels, calculate volume delta information, detect volume imbalances, and more.

NoteVolume footprints are available exclusively to users who have a Premium or Ultimate [plan](https://www.tradingview.com/pricing/). Accounts with lower-tier plans cannot use scripts that request volume footprint data with the [request.footprint()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.footprint) function.

The function’s signature is as follows:

```

request.footprint(ticks_per_row, va_percent, imbalance_percent) → series footprint
```

The ticks_per_row parameter specifies the size of each row in the calculated volume footprint, in ticks. It requires a positive “simple int” value representing a multiplier for the instrument’s minimum tick size. For example, if the argument is 100, the price range of each row equals the value of 100 * syminfo.mintick. The specified row size affects the total number of rows in each bar’s footprint. Increase the value for fewer rows with a larger size, or decrease the value for the opposite.

## ​request.footprint()​ (cont. 1)

The va_percent parameter accepts a “simple float” value specifying the percentage of the footprint’s total volume to use for calculating the bar’s Value Area (VA), where a value of 100 represents 100% of the total volume. Specifying an argument is optional. The default value is 70, meaning that the footprint’s VA includes 70% of the total volume.

The imbalance_percent parameter accepts a “simple float” value specifying the required percentage difference between “buy” and “sell” volume in adjacent footprint rows for detecting volume imbalances:
- The footprint considers a row to have a buy imbalance if the row’s “buy” volume exceeds the “sell” volume of the row below it by the specified percentage.
- The footprint considers a row to have a sell imbalance if the row’s “sell” volume exceeds the “buy” volume of the row above it by the given percentage.

Including an imbalance_percent argument is optional. The default value is 300, meaning that the “buy” or “sell” volume of a footprint row must be three times (300%) larger than the opposing volume of an adjacent row to signify an imbalance.

A call to the [request.footprint()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.footprint) function returns either the reference (ID) of a [footprint](https://www.tradingview.com/pine-script-reference/v6/#type_footprint) object that contains the volume footprint data for the current bar, or [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) if no footprint is available for that bar.

NoticeScripts cannot perform more than one footprint request with the [request.footprint()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.footprint) function. If a script contains multiple calls to this function, it raises a runtime error.
