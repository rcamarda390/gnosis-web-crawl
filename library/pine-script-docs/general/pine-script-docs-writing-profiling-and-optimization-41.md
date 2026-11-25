---
title: "Profiling and optimization: On this page["
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Profiling and optimization: On this page[."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization-40.md
---

# Profiling and optimization

> Source: https://www.tradingview.com/pine-script-docs/writing/profiling-and-optimization · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Profiling and optimization: On this page[.

## On this page[

- Introduction](#introduction)[
- Pine Profiler](#pine-profiler)[
- Profiling a script](#profiling-a-script)[
- Interpreting profiled results](#interpreting-profiled-results)[
- Single-line results](#single-line-results)[
- Code block results](#code-block-results)[
- User-defined function calls](#user-defined-function-calls)[
- When requesting other contexts](#when-requesting-other-contexts)[
- Insignificant, unused, and redundant code](#insignificant-unused-and-redundant-code)[
- A look into the Profiler's inner workings](#a-look-into-the-profilers-inner-workings)[
- Profiling across configurations](#profiling-across-configurations)[
- Repetitive profiling](#repetitive-profiling)[
- Optimization](#optimization)[
- Using built-ins](#using-built-ins)[
- Reducing repetition](#reducing-repetition)[
- Minimizing request.*() calls](#minimizing-request-calls)[
- Avoiding redrawing](#avoiding-redrawing)[
- Reducing drawing updates](#reducing-drawing-updates)[
- Storing calculated values](#storing-calculated-values)[
- Eliminating loops](#eliminating-loops)[
- Optimizing loops](#optimizing-loops)[
- Reducing loop calculations](#reducing-loop-calculations)[
- Loop-invariant code motion](#loop-invariant-code-motion)[
- Minimizing historical buffer calculations](#minimizing-historical-buffer-calculations)[
- Tips](#tips)[
- Working around Profiler overhead](#working-around-profiler-overhead)
