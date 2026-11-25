---
title: "pine-script-docs errors--RE10143"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/RE10143
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use pine-script-docs errors--RE10143."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-re10143-2.md
---

# pine-script-docs errors--RE10143

> Source: https://www.tradingview.com/pine-script-docs/errors/RE10143 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--RE10143.

[User Manual](https://www.tradingview.com/pine-script-docs)/[Errors and warnings](by-subject/pine-script-docs/general/pine-script-docs-errors-overview.md)/RE10143

## The requested historical offset (X) is beyond the historical buffer’s limit (Y)

In Pine Script®, a single script executes from start to end on each bar of the chart. After each execution on a confirmed bar, Pine’s runtime system commits (saves) data for a script’s variables and expressions on that bar to fixed-sized [historical buffers](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md). The script can retrieve past bar values from these buffers by using the [ [] history-referencing operator](/pine-script-docs/language/operators/#-history-referencing-operator) or the functions that reference history internally. For example, the expression myVar[500] retrieves the last saved value of the myVar variable as of 500 bars back.

By default, the runtime system automatically sizes a script’s buffers to store only what the script requires for the historical references that it performs across historical bars:
- The system first checks the historical references that the script executes on the first 244 bars of the dataset, then sets an initial buffer size based on those references. If the script uses constant historical offsets, or if the historical offsets used on subsequent bars do not exceed the buffer sizes, the script’s historical references work without issues.
- If the script requests data from beyond an initial buffer’s limit while executing across other historical bars, the system increases that buffer’s size and restarts the script. This process repeats as necessary until the system reaches the restart limit or the script loads successfully without exceeding a buffer’s boundaries.

This runtime error can occur in some rare cases if the system fails to determine the appropriate size of a buffer on historical bars after restarting a script several times. However, the error more commonly occurs when a script executes out-of-bounds historical references on [realtime bars](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md), because the system does not continue to resize historical buffers after the script loads.

## The requested historical offset (X) is beyond the historical buffer’s limit (Y) (cont. 1)

For example, the following script plots the value of [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) variable from 500 bars back on historical bars, then attempts to plot the value from 1000 bars back on realtime bars. The script initially loads successfully across the chart’s history. However, the script halts and raises the runtime error once a new realtime tick becomes available. The error is also reproducible by enabling [Bar Replay](https://www.tradingview.com/support/solutions/43000712747-bar-replay-how-and-why-to-test-a-strategy-in-the-past/) and pressing “Forward” once. The automatic historical buffer for the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) series in this example contains only 500 past values. It does not contain 1000, because the script does not reference values from 1000 bars back on any historical bars, and the system does not resize the buffer on realtime bars. Consequently, the historical offset of 1000 on the first realtime bar is beyond the historical buffer’s limit:

```
//@version=6
indicator("Historical buffer error on realtime bars demo")

// This code works as expected on historical bars, but it fails with an error on the first *realtime tick*.
// On historical bars, the maximum historical offset that the script requires is 500 bars back, so the system sets the
// buffer size for the `close` series to include only 500 past values. As such, an offset of 1000 is *out of bounds*.
float myVar = close[barstate.ishistory ? 500 : 1000]
plot(myVar)
```

To resolve such errors, programmers must ensure that their scripts’ historical buffers have a sufficient size to accommodate historical references on all bars. See below to learn more.
