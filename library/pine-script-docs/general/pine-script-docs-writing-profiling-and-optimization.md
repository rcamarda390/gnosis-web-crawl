---
title: "Profiling and optimization"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Profiling and optimization."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-2.md
---

# Profiling and optimization

> Source: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Profiling and optimization.

## Introduction

Pine Script® is a cloud-based compiled language geared toward efficient repeated script execution. When a user adds a Pine script to a chart, it executes numerous times, once for each available bar or tick in the data feeds it accesses, as explained in this manual's [Execution model](by-subject/pine-script-docs/general/pine-script-docs-language-execution-model.md) page.

The Pine Script compiler automatically performs several internal optimizations to accommodate scripts of various sizes and help them run smoothly. However, such optimizations do not prevent performance bottlenecks in script executions. As such, it's up to programmers to [profile](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) a script's runtime performance and identify ways to modify critical code blocks and lines when they need to improve execution times.

This page covers how to profile and monitor a script's runtime and executions with the [Pine Profiler](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) and explains some ways programmers can modify their code to [optimize](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) runtime performance.

For a quick introduction, see the following video, where we profile an example script and optimize it step-by-step, examining several common script inefficiencies and explaining how to avoid them along the way: [Play](https://youtube.com/watch?v=dQ7sbzWL0Dk)

## Pine Profiler

Before diving into [optimization](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md), it's prudent to evaluate a script's runtime and pinpoint bottlenecks, i.e., areas in the code that substantially impact overall performance. With these insights, programmers can ensure they focus on optimizing where it truly matters instead of spending time and effort on low-impact code.

Enter the Pine Profiler, a powerful utility that analyzes the executions of all significant code lines and blocks in a script and displays helpful performance information next to the lines inside the Pine Editor. By inspecting the Profiler's results, programmers can gain a clearer perspective on a script's overall runtime, the distribution of runtime across its significant code regions, and the critical portions that may need extra attention and optimization.

## Profiling a script

The Pine Profiler can analyze the runtime performance of any editable script coded in Pine Script v6. To profile a script, add it to the chart, open the source code in the Pine Editor, and turn on the “Profiler mode” switch in the dropdown accessible via the “More” option in the top-right corner:

We will use the script below for our initial profiling example, which calculates a custom oscillator based on average distances from the [close](https://www.tradingview.com/pine-script-reference/v6/#var_close) price to upper and lower percentiles over lengthInput bars. It includes a few different types of significant code regions, which come with some differences in [interpretation](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) while profiling:
