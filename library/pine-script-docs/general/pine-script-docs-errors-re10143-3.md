---
title: "pine-script-docs errors--RE10143: Potential fixes (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/RE10143
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use pine-script-docs errors--RE10143: Potential fixes (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-re10143.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-re10143-2.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-re10143-4.md
---

# pine-script-docs errors--RE10143

> Source: https://www.tradingview.com/pine-script-docs/errors/RE10143 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--RE10143: Potential fixes (cont. 1).

## Potential fixes (cont. 1)

```
//@version=6
indicator("Use `max_bars_back()` demo")

//@variable The `close` value from 500 bars back on historical bars, and 1000 bars back on realtime bars.
float myVar = close[barstate.ishistory ? 500 : 1000]
plot(myVar)

// This call prevents the runtime error. It specifies that the buffer for the `close` series stores data for
// 1000 previous bars, which is the *minimum* historical depth that the script requires on realtime bars.
max_bars_back(close, 1000)
```

Note that:
- Scripts can include a [max_bars_back()](https://www.tradingview.com/pine-script-reference/v6/#fun_max_bars_back) function call at any location in the script. In our example above, the call occurs after the historical reference on the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) variable.

#### Use the ​max_bars_back​ parameter

The max_bars_back parameter of the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) and [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) functions is an alternative to [max_bars_back()](https://www.tradingview.com/pine-script-reference/v6/#fun_max_bars_back) that defines the initial size of all series in a script if it has a specified argument. This parameter can offer convenience in cases where multiple series require manually defined buffers. However, it’s crucial to understand that increasing the size of every historical buffer in a script can negatively impact its runtime performance and memory consumption. Therefore, for resource efficiency, we typically recommend using the [max_bars_back()](https://www.tradingview.com/pine-script-reference/v6/#fun_max_bars_back) function to size only specific buffers instead of sizing every buffer with this parameter. The only exception is if all or most of the series in the script actually require historical buffers with a specific size and the runtime system fails to determine that size automatically.

## Potential fixes (cont. 2)

#### Use the larger historical reference on early bars

An alternative way to increase the size of a specific historical buffer is to use the largest required offset in historical references on early bars, regardless of whether the script requires that offset on those bars. The runtime system analyzes that historical offset while the script loads and sets the buffer’s size accordingly.

For example, the script version below includes the offset of 1000 in the history-referencing operation on the first bar, where the [barstate.isfirst](https://www.tradingview.com/pine-script-reference/v6/#var_barstate.isfirst) value is true. This change makes no practical difference in the historical output, because the operation returns [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) for any nonzero offset on the first bar. However, it resolves the error because it causes the script to request data for 1000 bars back on a historical bar, forcing the system to create a buffer that maintains the latest 1000 past [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) values:

```
//@version=6
indicator("Larger historical reference on early bars demo")

// This code works as expected on historical and realtime bars.
// Setting the offset to 1000 on the first bar forces the system to create a 1000-bar buffer for the `close` series.
float myVar = close[barstate.isfirst ? 1000 : barstate.ishistory ? 500 : 1000]
plot(myVar)
```
