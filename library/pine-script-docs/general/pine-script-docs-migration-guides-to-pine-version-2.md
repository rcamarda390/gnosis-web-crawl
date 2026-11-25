---
title: "To Pine Script® version 2"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-2
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use To Pine Script® version 2."
relates_to:
---

# To Pine Script® version 2

> Source: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-2 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use To Pine Script® version 2.

Pine Script version 2 is fully backwards compatible with version 1. As a result, all v1 scripts can be converted to v2 by adding the //@version=2 annotation to them.

An example v1 script:

```
study("Simple Moving Average", shorttitle="SMA")
src = close
length = input(10)
plot(sma(src, length))
```

The converted v2 script:

```
//@version=2
study("Simple Moving Average", shorttitle="SMA")
src = close
length = input(10)
plot(sma(src, length))
```

[

Previous

#### To Pine Script® version 3](/pine-script-docs/migration-guides/to-pine-version-3)
