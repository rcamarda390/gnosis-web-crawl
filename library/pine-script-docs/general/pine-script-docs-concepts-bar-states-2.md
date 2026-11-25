---
title: "Bar states: ​barstate.isnew​"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/bar-states
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Bar states: ​barstate.isnew​."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-bar-states.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-bar-states-3.md
---

# Bar states

> Source: https://www.tradingview.com/pine-script-docs/concepts/bar-states · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Bar states: ​barstate.isnew​.

## ​barstate.isnew​

[barstate.isnew](https://www.tradingview.com/pine-script-reference/v6/#var_barstate%7Bdot%7Disnew) is true on all historical bars and on the realtime bar's first (opening) update.

All historical bars are considered new bars because the Pine Script® runtime executes your script on each bar sequentially, from the chart's first bar in time, to the last. Each historical bar is thus discovered by your script as it executes, bar to bar.

[barstate.isnew](https://www.tradingview.com/pine-script-reference/v6/#var_barstate%7Bdot%7Disnew) can be useful to reset [varip](https://www.tradingview.com/pine-script-reference/v6/#kw_varip) variables when a new realtime bar comes in. The following code will reset updateNo to 1 on all historical bars and at the beginning of each realtime bar. It calculates the number of realtime updates during each realtime bar:

```
//@version=6
indicator("")
updateNo() =>
    varip int updateNo = na
    if barstate.isnew
        updateNo := 1
    else
        updateNo += 1
plot(updateNo())
```

## ​barstate.isconfirmed​

[barstate.isconfirmed](https://www.tradingview.com/pine-script-reference/v6/#var_barstate%7Bdot%7Disconfirmed) is true on all historical bars and on the last (closing) update of a realtime bar.

It can be useful to avoid repainting by requiring the realtime bar to be closed before a condition can become true. We use it here to hold plotting of our RSI until the realtime bar closes and becomes an elapsed realtime bar. It will plot on historical bars because [barstate.isconfirmed](https://www.tradingview.com/pine-script-reference/v6/#var_barstate%7Bdot%7Disconfirmed) is always true on them:

```
//@version=6
indicator("")
myRSI = ta.rsi(close, 20)
plot(barstate.isconfirmed ? myRSI : na)
```

[barstate.isconfirmed](https://www.tradingview.com/pine-script-reference/v6/#var_barstate%7Bdot%7Disconfirmed) will not work when used in a [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request%7Bdot%7Dsecurity) call.

## ​barstate.islastconfirmedhistory​

[barstate.islastconfirmedhistory](https://www.tradingview.com/pine-script-reference/v6/#var_barstate%7Bdot%7Dislastconfirmedhistory) is true if the script is executing on the dataset's last bar when the market is closed, or on the bar immediately preceding the realtime bar if the market is open.

It can be used to detect the first realtime bar with barstate.islastconfirmedhistory[1], or to postpone server-intensive calculations until the last historical bar, which would otherwise be undetectable on open markets.
