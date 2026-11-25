---
title: "Profiling and optimization: Working around Profiler overhead (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Profiling and optimization: Working around Profiler overhead (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-39.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-41.md
---

# Profiling and optimization

> Source: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Profiling and optimization: Working around Profiler overhead (cont. 1).

## Working around Profiler overhead (cont. 1)

As a demonstration, this script contains a gcd() function that uses a naive algorithm to calculate the [greatest common divisor](https://en.wikipedia.org/wiki/Greatest_common_divisor) of two integers. The function initializes its result using the smallest absolute value of the two numbers. Then, it reduces the value of the result by one within a [while](https://www.tradingview.com/pine-script-reference/v6/#kw_while) loop until it can divide both numbers without remainders. This structure entails that the loop will iterate up to N times, where N is the smallest of the two arguments.

In this example, the script plots the value of gcd(10000, 10000 + bar_index). The smallest of the two arguments is always 10,000 in this case, meaning the [while](https://www.tradingview.com/pine-script-reference/v6/#kw_while) loop within the function will require up to 10,000 iterations per script execution, depending on the [bar_index](https://www.tradingview.com/pine-script-reference/v6/#var_bar_index) value:

```
//@version=6
indicator("Script takes too long while profiling demo")

//@function Calculates the greatest common divisor of `a` and `b` using a naive algorithm.
gcd(int a, int b) =>
    //@variable The greatest common divisor.
    int result = math.max(math.min(math.abs(a), math.abs(b)), 1)
    // Reduce the `result` by 1 until it divides `a` and `b` without remainders.
    while result > 0
        if a % result == 0 and b % result == 0
            break
        result -= 1
    // Return the `result`.
    result

plot(gcd(10000, 10000 + bar_index), "GCD")
```

When we add the script to our chart, it takes a while to execute across our chart's data, but it does not raise an error. However, after enabling the [Profiler](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md), the script raises a runtime error stating that it exceeded the Premium plan's [runtime limit](https://www.tradingview.com/support/solutions/43000579793/) (40 seconds):

## Working around Profiler overhead (cont. 2)

Our current chart has over 20,000 historical bars, which may be too many for the script to handle within the alloted time while the [Profiler](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) is active. We can try limiting the number of historical executions to work around the issue in this case.

Below, we included calc_bars_count = 10000 in the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator) function, which limits the script's available history to the most recent 10,000 historical bars. After restricting the script's historical executions, it no longer exceeds the Premium plan's limit while profiling, so we can now inspect its performance results:

```
//@version=6
indicator("Script takes too long while profiling demo", calc_bars_count = 10000)

//@function Calculates the greatest common divisor of `a` and `b` using a naive algorithm.
gcd(int a, int b) =>
    //@variable The greatest common divisor.
    int result = math.max(math.min(math.abs(a), math.abs(b)), 1)
    // Reduce the `result` by 1 until it divides `a` and `b` without remainders.
    while result > 0
        if a % result == 0 and b % result == 0
            break
        result -= 1
    // Return the `result`.
    result

plot(gcd(10000, 10000 + bar_index), "GCD")
```

TipThis process might require trial and error, because identifying the number of executions that a computationally heavy script can handle before timing out is not necessarily straightforward. If a script takes too long to execute after enabling the [Profiler](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md), experiment with different ways to limit its executions until you can profile it successfully.

[

Previous

#### Debugging](/pine-script-docs/writing/debugging)[

Next

#### Publishing scripts](/pine-script-docs/writing/publishing)
