---
title: "To Pine Script® version 5: Renamed functions and parameters"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-5
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use To Pine Script® version 5: Renamed functions and parameters."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-5-6.md
  - by-subject/pine-script-docs/general/pine-script-docs-migration-guides-to-pine-version-5-8.md
---

# To Pine Script® version 5

> Source: https://www.tradingview.com/pine-script-docs/migration-guides/to-pine-version-5 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use To Pine Script® version 5: Renamed functions and parameters.

## Renamed functions and parameters

#### No namespace change

| v4 | v5 |
| study(<...>, resolution, resolution_gaps, <...>) | indicator(<...>, timeframe, timeframe_gaps, <...>) |
| strategy.entry(long) | strategy.entry(direction) |
| strategy.order(long) | strategy.order(direction) |
| time(resolution) | time(timeframe) |
| time_close(resolution) | time_close(timeframe) |
| nz(x, y) | nz(source, replacement) |

#### ​“ta” namespace for technical analysis functions and variables

##### Indicator functions and variables

| v4 | v5 |
| accdist | ta.accdist |
| alma() | ta.alma() |
| atr() | ta.atr() |
| bb() | ta.bb() |
| bbw() | ta.bbw() |
| cci() | ta.cci() |
| cmo() | ta.cmo() |
| cog() | ta.cog() |
| dmi() | ta.dmi() |
| ema() | ta.ema() |
| hma() | ta.hma() |
| iii | ta.iii |
| kc() | ta.kc() |
| kcw() | ta.kcw() |
| linreg() | ta.linreg() |
| macd() | ta.macd() |
| mfi() | ta.mfi() |
| mom() | ta.mom() |
| nvi | ta.nvi |
| obv | ta.obv |
| pvi | ta.pvi |
| pvt | ta.pvt |
| rma() | ta.rma() |
| roc() | ta.roc() |
| rsi(x, y) | ta.rsi(source, length) |
| sar() | ta.sar() |
| sma() | ta.sma() |
| stoch() | ta.stoch() |
| supertrend() | ta.supertrend() |
| swma(x) | ta.swma(source) |
| tr | ta.tr |
| tr() | ta.tr() |
| tsi() | ta.tsi() |
| vwap | ta.vwap |
| vwap(x) | ta.vwap(source) |
| vwma() | ta.vwma() |
| wad | ta.wad |
| wma() | ta.wma() |
| wpr() | ta.wpr() |
| wvad | ta.wvad |

##### Supporting functions

## Renamed functions and parameters (cont. 1)

| v4 | v5 |
| barsince() | ta.barsince() |
| change() | ta.change() |
| correlation(source_a, source_b, length) | ta.correlation(source1, source2, length) |
| cross(x, y) | ta.cross(source1, source2) |
| crossover(x, y) | ta.crossover(source1, source2) |
| crossunder(x, y) | ta.crossunder(source1, source2) |
| cum(x) | ta.cum(source) |
| dev() | ta.dev() |
| falling() | ta.falling() |
| highest() | ta.highest() |
| highestbars() | ta.highestbars() |
| lowest() | ta.lowest() |
| lowestbars() | ta.lowestbars() |
| median() | ta.median() |
| mode() | ta.mode() |
| percentile_linear_interpolation() | ta.percentile_linear_interpolation() |
| percentile_nearest_rank() | ta.percentile_nearest_rank() |
| percentrank() | ta.percentrank() |
| pivothigh() | ta.pivothigh() |
| pivotlow() | ta.pivotlow() |
| range() | ta.range() |
| rising() | ta.rising() |
| stdev() | ta.stdev() |
| valuewhen() | ta.valuewhen() |
| variance() | ta.variance() |

#### ​“math” namespace for math-related functions and variables

| v4 | v5 |
| abs(x) | math.abs(number) |
| acos(x) | math.acos(number) |
| asin(x) | math.asin(number) |
| atan(x) | math.atan(number) |
| avg() | math.avg() |
| ceil(x) | math.ceil(number) |
| cos(x) | math.cos(angle) |
| exp(x) | math.exp(number) |
| floor(x) | math.floor(number) |
| log(x) | math.log(number) |
| log10(x) | math.log10(number) |
| max() | math.max() |
| min() | math.min() |
| pow() | math.pow() |
| random() | math.random() |
| round(x, precision) | math.round(number, precision) |
| round_to_mintick(x) | math.round_to_mintick(number) |
| sign(x) | math.sign(number) |
| sin(x) | math.sin(angle) |
| sqrt(x) | math.sqrt(number) |
| sum() | math.sum() |
| tan(x) | math.tan(angle) |
| todegrees() | math.todegrees() |
| toradians() | math.toradians() |

#### ​“request” namespace for functions that request external data
