---
title: "pine-script-docs errors--RE10139: Other possible error sources and their fixes"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/RE10139
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use pine-script-docs errors--RE10139: Other possible error sources and their fixes."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-re10139.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-re10139-5.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-re10139-7.md
---

# pine-script-docs errors--RE10139

> Source: https://www.tradingview.com/pine-script-docs/errors/RE10139 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--RE10139: Other possible error sources and their fixes.

## Other possible error sources and their fixes

There are a few other factors that can significantly impact a script’s memory demands, including:
- An excessive use of request.*() function calls.
- An unnecessary or improper use of the max_bars_back parameter.
- Excessive historical buffer calculations.
- Inefficient drawing management.
- The generation of many strategy orders and trades.

The sections below explain the best practices for reducing these issues to optimize a script’s memory use.

#### Minimize ​request.*()​ calls

The request.*() functions can be computationally expensive to call, because they retrieve data from additional datasets and perform extra calculations on that data. Data requests often require significant runtime and memory resources. Excessive or inefficient data requests can easily cause a script to reach its memory limit.

This memory consumption is especially substantial for scripts that request data from [lower timeframes](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) with [request.security_lower_tf()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security_lower_tf), because the function returns the IDs of [arrays](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md) that contain intrabar data for each bar in the script’s main dataset. For example, a script that requests one-minute data from a “1D” chart creates a new array containing hundreds of intrabar data points on each bar. The system must allocate sufficient memory to store each of those large arrays so that the script can access them later in the main context. Maintaining that much data in memory requires a significant amount of resources.

## Other possible error sources and their fixes (cont. 1)

Programmers can reduce the memory requirements of a script’s requests by:
- Removing unnecessary request.*() function calls from the script.
- Changing the timeframe of a request to a higher timeframe to reduce the number of retrieved data points.
- Combining multiple requests to the same dataset into a single request.*() call.
- Using the request.*() function’s calc_bars_count parameter to limit the number of historical bars in the requested dataset.

See the [Minimizing request.*() calls](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) section of the [Profiling and optimization](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) page to learn more about optimizing data requests.

#### Use ​max_bars_back​ only when necessary

The max_bars_back parameter of an [indicator](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) or [strategy](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy) script sets the size of the [historical buffers](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) for all series in a script. Each buffer determines the number of historical data points that the system maintains in memory for the script’s variables and expressions.

By default, the Pine Script® runtime system attempts to automatically define an appropriate buffer for each variable and expression. Therefore, using the max_bars_back parameter or [max_bars_back()](https://www.tradingview.com/pine-script-reference/v6/#fun_max_bars_back) function is typically necessary only in the rare case where the system cannot determine a sufficient buffer size. See the error page [The requested historical offset (X) is beyond the historical buffer’s limit (Y)](by-subject/pine-script-docs/general/pine-script-docs-errors-re10143.md) to learn about the potential causes of this issue.
