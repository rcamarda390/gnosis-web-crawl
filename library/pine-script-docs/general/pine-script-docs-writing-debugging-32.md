---
title: "Debugging: Inspecting loops (cont. 4)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/debugging
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Debugging: Inspecting loops (cont. 4)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-31.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-33.md
---

# Debugging

> Source: https://www.tradingview.com/pine-script-docs/writing/debugging · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Debugging: Inspecting loops (cont. 4).

## Inspecting loops (cont. 4)

This simple script calculates a pseudorandom sample from a [binomial distribution](https://en.wikipedia.org/wiki/Binomial_distribution) using a [for](https://www.tradingview.com/pine-script-reference/v6/#kw_for) loop. The plotted sample series represents the number of [math.random()](https://www.tradingview.com/pine-script-reference/v6/#fun_math.random) calls across trialsInput iterations that return a value not exceeding the probabilityInput value. On each iteration where success is false, the loop skips the rest of its block and moves to the next iteration. On other iterations, it increments the sample value by one:

```
//@version=6
indicator("Tracing loop executions demo", "Binomial sample")

//@variable The probability that each random trial succeeds.
float probabilityInput = input.float(0.5, "Success probability", 0.0, 1.0)
//@variable The number of random trials to test.
float trialsInput = input.int(10, "Trials", 1)

//@variable Random sample from a binomial distribution, i.e., the number of successes from `trialsInput` random trials.
int sample = 0

// Execute `trialsInput` loop iterations to calculate the `sample`.
for trial = 1 to trialsInput
    //@variable A pseudorandom value between 0 and 1.
    float randValue = math.random()
    //@variable `true` if the `randValue` is less than or equal to the `probabilityInput`, `false` otherwise.
    bool success = randValue <= probabilityInput
    // Skip the rest of the iteration if `success` is `false`.
    if not success
        continue
    // Otherwise, add 1 to the `sample`.
    sample += 1

// Plot the `sample` as teal columns.
plot(sample, "Binomial sample", color.teal, 1, plot.style_columns)
```

## Inspecting loops (cont. 5)

Below, we added log.*() function calls to generate [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) at specific points in the loop’s local block across iterations. Each loop iteration creates two new logs. The first log shows formatted text containing the local trial, randValue, and success variables’ values. The second log depends on the [if](https://www.tradingview.com/pine-script-reference/v6/#kw_if) statement. When the statement’s local code executes, the log is a "CONTINUE" message with the “warning” level. Otherwise, the second log is an “info” message containing the current iteration’s sample value:

## Inspecting loops (cont. 6)

```
//@version=6
indicator("Tracing loop executions demo")

//@variable The probability that each random trial succeeds.
float probabilityInput = input.float(0.5, "Success probability", 0.0, 1.0)
//@variable The number of random trials to test.
float trialsInput = input.int(10, "Trials", 1)

//@variable Random sample from a binomial distribution, i.e., the number of successes from `trialsInput` random trials.
int sample = 0

// Log a message to mark the point before the start of the loop.
log.warning("---------------- LOOP START (bar {0,number,#})", bar_index)

// Execute `trialsInput` loop iterations to calculate the `sample`.
for trial = 1 to trialsInput
    //@variable A pseudorandom value between 0 and 1.
    float randValue = math.random()
    //@variable `true` if the `randValue` is less than or equal to the `probabilityInput`, `false` otherwise.
    bool success = randValue <= probabilityInput
    // Log a message containing the `trial`, `randValue`, and `success` information.
    log.info("trial: {0}, randValue: {1,number,#.########}, success: {2}", trial, randValue, success)
    // Skip the rest of the iteration if `success` is `false`.
    if not success
        // Log a message before the `continue` statement.
        log.warning("CONTINUE")
        continue
    // Otherwise, add 1 to the `sample`.
    sample += 1
    // Log a message showing the iteration's `sample` value.
    log.info("sample: {0}", sample)

// Log a message to mark the point after the loop ends.
log.warning("---------------- LOOP END\n\n")

// Plot the `sample` as teal columns.
plot(sample, "Binomial sample", color.teal, 1, plot.style_columns)
```
