---
title: "Profiling and optimization: A look into the Profiler's inner workings"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Profiling and optimization: A look into the Profiler's inner workings."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-13.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-15.md
---

# Profiling and optimization

> Source: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Profiling and optimization: A look into the Profiler's inner workings.

## A look into the Profiler's inner workings

The Pine Profiler wraps all necessary code regions with specialized internal functions to track and collect required information across script executions. It then passes the information to additional calculations that organize and display the performance results inside the Pine Editor. This section gives users a peek into how the Profiler applies internal functions to wrap Pine code and collect performance data.

There are two main internal (non-Pine) functions the Profiler wraps significant code with to facilitate runtime analysis. The first function retrieves the current system time at specific points in the script's execution, and the second maps cumulative elapsed time and execution data to specific code regions. We represent these functions in this explanation as System.timeNow() and registerPerf() respectively.

When the Profiler detects code that requires analysis, it adds System.timeNow() above the code to get the initial time before execution. Then, it adds registerPerf() below the code to map and accumulate the elapsed time and number of executions. The elapsed time added on each registerPerf() call is the System.timeNow() value after the execution minus the value before the execution.

The following pseudocode outlines this process for a [single line](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) of code, where _startX represents the starting time for the lineX line:

```
long _startX = System.timeNow()
<code_line_to_analyze>
registerPerf(System.timeNow() - _startX, lineX)
```

The process is similar for [code blocks](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md). The difference is that the registerPerf() call maps the data to a range of lines rather than a single line. Here, lineX represents the first line in the code block, and lineY represents the block's last line:

```
long _startX = System.timeNow()
<code_block_to_analyze>
registerPerf(System.timeNow() - _startX, lineX, lineY)
```

## A look into the Profiler's inner workings (cont. 1)

Note that:
- In the above snippets, long, System.timeNow(), and registerPerf() represent internal code, not Pine Script code.

Let's now look at how the Profiler wraps a full script and all its significant code. We will start with this script, which calculates three pseudorandom series and displays their average result. The script utilizes an [object](by-subject/pine-script-docs/general/pine-script-docs-language-objects.md) of a [user-defined type](by-subject/pine-script-docs/general/pine-script-docs-language-type-system.md) to store a pseudorandom state, a [method](by-subject/pine-script-docs/general/pine-script-docs-language-methods.md) to calculate new values and update the state, and an [if…else if](by-subject/pine-script-docs/general/pine-script-docs-language-conditional-structures.md) structure to update each series based on generated values:

```
//@version=6
indicator("Profiler's inner workings demo")

int seedInput = input.int(12345, "Seed")

type LCG
    float state

method generate(LCG this, int generations = 1) =>
    float result = 0.0
    for i = 1 to generations
        this.state := 16807 * this.state % 2147483647
        result += this.state / 2147483647
    result / generations

var lcg = LCG.new(seedInput)

var float val0 = 1.0
var float val1 = 1.0
var float val2 = 1.0

if lcg.generate(10) < 0.5
    val0 *= 1.0 + (2.0 * lcg.generate(50) - 1.0) * 0.1
else if lcg.generate(10) < 0.5
    val1 *= 1.0 + (2.0 * lcg.generate(50) - 1.0) * 0.1
else if lcg.generate(10) < 0.5
    val2 *= 1.0 + (2.0 * lcg.generate(50) - 1.0) * 0.1

plot(math.avg(val0, val1, val2), "Average pseudorandom result", color.purple)
```

The Profiler will wrap the entire script and all necessary code regions, excluding any [insignificant, unused, or redundant code](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md), with the aforementioned internal functions to collect performance data. The pseudocode below demonstrates how this process applies to the above script:
