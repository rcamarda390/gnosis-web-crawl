---
title: "Debugging: Debugging objects of UDTs (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/debugging
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Debugging: Debugging objects of UDTs (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-debugging-38.md
---

# Debugging

> Source: https://www.tradingview.com/pine-script-docs/writing/debugging · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Debugging: Debugging objects of UDTs (cont. 3).

## Debugging objects of UDTs (cont. 3)

Note that:
- The script calls [log.info()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.info) on confirmed bars and [log.warning()](https://www.tradingview.com/pine-script-reference/v6/#fun_log.warning) on open bars, allowing users to [filter](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) the results by [logging level](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) in the Pine Logs pane.

## Organization and readability

Source code that is organized and easy to read is typically simpler to debug. Furthermore, well-written code is more straightforward for programmers to maintain and improve over time. Therefore, we recommend prioritizing organization and readability throughout the script-writing process, especially while debugging.

Below are a few helpful coding recommendations based on our [Style guide](by-subject/pine-script-docs/general/pine-script-docs-writing-style-guide.md) and best practices:
- Follow the [script organization](by-subject/pine-script-docs/general/pine-script-docs-writing-style-guide.md) guidelines. Organizing scripts based on this structure makes different parts of the code simple to locate and inspect.
- Use identifiers that you can read, distinguish, and understand. When a code contains unclear identifiers, it is often harder to debug efficiently. See our [Naming conventions](by-subject/pine-script-docs/general/pine-script-docs-writing-style-guide.md) to learn our recommended identifier format.
- Use type keywords to signify the qualified types that variables and parameters can accept. Although Pine can usually infer variable and parameter types, declaring them explicitly improves readability and helps programmers distinguish between assignment and reassignment operations. Plus, it enables Pine’s autosuggest feature to display more relevant type-based suggestions.
- Document the code using comments and [compiler annotations](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md) (//@function, //@variable, etc.). The Pine Editor’s autosuggest displays the text from annotations when the mouse pointer hovers over identifiers, making it simple to recall what different parts of the code represent.

[

Previous

#### Style guide](/pine-script-docs/writing/style-guide)[

Next

#### Profiling and optimization](/pine-script-docs/writing/profiling-and-optimization)

## On this page[

- Introduction](#introduction)[
- Common debug outputs](#common-debug-outputs)[
- Pine Logs](#pine-logs)[
- Creating logs](#creating-logs)[
- Inspecting logs](#inspecting-logs)[
- Filtering logs](#filtering-logs)[
- Logging level](#logging-level)[
- Start date](#start-date)[
- Character and pattern search](#character-and-pattern-search)[
- Match case](#match-case)[
- Whole word](#whole-word)[
- Regex](#regex)[
- Custom code filters](#custom-code-filters)[
- Pine drawings](#pine-drawings)[
- Labels](#labels)[
- Drawing on successive bars](#drawing-on-successive-bars)[
- Drawing at the end of the chart](#drawing-at-the-end-of-the-chart)[
- Tables](#tables)[
- Plots and chart colors](#plots-and-chart-colors)[
- Plotting numbers](#plotting-numbers)[
- Plotting without affecting the scale](#plotting-without-affecting-the-scale)[
- Plotting and coloring conditions](#plotting-and-coloring-conditions)[
- Tips and techniques](#tips-and-techniques)[
- Decomposing expressions](#decomposing-expressions)[
- Extracting data from local scopes](#extracting-data-from-local-scopes)[
- Extraction using return expressions](#extraction-using-return-expressions)[
- Extraction using reference types](#extraction-using-reference-types)[
- Inspecting loops](#inspecting-loops)[
- Collecting loop information](#collecting-loop-information)[
- Tracing loop executions](#tracing-loop-executions)[
- Debugging collections](#debugging-collections)[
- Displaying collection strings](#displaying-collection-strings)[
- Inspecting individual elements](#inspecting-individual-elements)[
- Debugging objects of UDTs](#debugging-objects-of-udts)[
- Organization and readability](#organization-and-readability)
