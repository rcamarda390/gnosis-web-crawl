---
title: "pine-script-docs errors--CE10117: Replacing custom code with built-ins (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/CE10117
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use pine-script-docs errors--CE10117: Replacing custom code with built-ins (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117-17.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117-19.md
---

# pine-script-docs errors--CE10117

> Source: https://www.tradingview.com/pine-script-docs/errors/CE10117 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--CE10117: Replacing custom code with built-ins (cont. 2).

## Replacing custom code with built-ins (cont. 2)

```
//@version=6
indicator("Replacing custom code with built-ins demo", overlay = true)

//@variable The number of bars in the weighted moving average.
int lengthInput = input.int(20, "WMA length", 2)

//@variable The 20-bar weighted average of `hlc3` values.
float wmaSeries = ta.wma(hlc3, 20)
//@variable The daily VWAP.
float vwapSeries = ta.vwap

// Plot both series on the chart.
plot(wmaSeries, "WMA", wmaSeries > vwapSeries ? color.green : color.red, 3)
plot(vwapSeries, "VWAP", color.orange)
```

## Splitting the script into parts

If a script causes the “too many tokens” error, and no manual source code revisions resolve it without compromising the script’s logic, the typical solution is to split the code into two or more smaller scripts or offload reusable code components into [libraries](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md). Distributing a script’s logic across multiple scripts directly reduces the compiled tokens from a single source code.

Programmers can try any of the following to split a large script’s logic, depending on the types of code it uses and the tasks that it performs:
- If the script contains multiple large function or method definitions, consider exporting them from a separate library, and importing that library into the script. Likewise, if the script contains several lengthy statements, consider defining exported library functions to [encapsulate](by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md) those statements, if possible. Moving functions to libraries often fixes the problem, because libraries are compiled independently and their code does not directly affect the compiled size of the scripts that import them. A single script can import multiple libraries, provided their combined size does not exceed 1 million tokens. Refer to the [Libraries](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md) page to learn more about library scripts and how to use them.
- If the script performs multiple independent tasks, create independent scripts for each task instead. For example, if a script calculates multiple complex indicators for no reason other than to consolidate them into a single source code, move each indicator’s logic into a separate script to keep compiled sizes low.

## Splitting the script into parts (cont. 1)

- If the script performs a lengthy set of related calculations, consider creating separate indicators for intermediate stages of those calculations, then use [plots](by-subject/pine-script-docs/general/pine-script-docs-visuals-plots.md) and [source inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) to pass data between them. To learn more about connecting scripts to other scripts, refer to the [How to apply an indicator or strategy to another indicator](https://www.tradingview.com/support/solutions/43000474048/) article in our Help Center. Note that charts allow up to 24 total indicator-on-indicator connections, and a maximum of 11 indicators connected sequentially (i.e., indicator_1 -> indicator_2 -> ... indicator_11). See [this related article](https://www.tradingview.com/support/solutions/43000602128/) in our Help Center for more information.

[

Previous

#### CE10101](/pine-script-docs/errors/CE10101)[

Next

#### CW10003](/pine-script-docs/errors/CW10003)
