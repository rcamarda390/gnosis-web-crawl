---
title: "pine-script-docs errors--RE10143: The requested historical offset (X) is beyond the historical buffer’s limit (Y) (cont."
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/RE10143
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use pine-script-docs errors--RE10143: The requested historical offset (X) is beyond the historical buffer’s limit (Y) (cont.."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-re10143.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-re10143-3.md
---

# pine-script-docs errors--RE10143

> Source: https://www.tradingview.com/pine-script-docs/errors/RE10143 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--RE10143: The requested historical offset (X) is beyond the historical buffer’s limit (Y) (cont..

## The requested historical offset (X) is beyond the historical buffer’s limit (Y) (cont. 2)

NoticeThe maximum possible buffer size for most variables is 5000, and referring further into the past causes a different runtime error. To prevent a script from referencing more than 5000 previous bars of data, use an expression such as math.min(myOffset, 5000) as the offset in history-referencing operations.

## Potential fixes

The following sections explain the different ways to explicitly define appropriate buffer sizes to accommodate historical references. Using these techniques is necessary only if a script’s historical references cause this runtime error. In most other cases, we typically recommend relying on automatic buffer sizing.

NoticeWhen defining buffer sizes manually using any of these techniques, ensure that you specify the smallest possible buffer sizes that the script requires for its historical references. Buffers that are larger than what a script requires can significantly impact the script’s performance. For example, setting a buffer’s size to include 5000 past values when a script requires only 700 bars back causes an excessive use of memory. In some cases, buffers that are too large can push a script to its [memory limit](by-subject/pine-script-docs/general/pine-script-docs-errors-re10139.md).

#### Use the ​max_bars_back()​ function

The built-in [max_bars_back()](https://www.tradingview.com/pine-script-reference/v6/#fun_max_bars_back) function explicitly sets the initial size of the historical buffer for a specified variable. If automatic buffer sizing fails, or if a script references deeper history on only realtime bars, programmers can use this function to specify appropriate buffers for specific series to accommodate historical references for up to 5000 bars back.

For example, to resolve the error in our initial script above, we can add the call max_bars_back(close, 1000) to specify that the buffer for the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) series stores at least the latest 1000 past values. With the appropriate buffer size explicitly defined, the script performs its historical references successfully on realtime bars without raising an error:
