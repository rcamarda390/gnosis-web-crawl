---
title: "Publishing scripts: Source code (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/writing/publishing
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Publishing scripts: Source code (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-publishing-4.md
  - by-subject/pine-script-docs/general/pine-script-docs-writing-publishing-6.md
---

# Publishing scripts

> Source: https://www.tradingview.com/pine-script-docs/writing/publishing · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Publishing scripts: Source code (cont. 1).

## Source code (cont. 1)

When preparing source code to publish:
- Ensure the code is original to you and provides a potentially helpful script for the community.
- Use debugging techniques such as [Pine Logs](by-subject/pine-script-docs/general/pine-script-docs-writing-debugging.md) to verify that the script works as intended, and to find and fix any issues in its calculations or logic.
- Fix any higher-timeframe [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) calls that use a non-offset expression argument and [barmerge.lookahead_on](https://www.tradingview.com/pine-script-reference/v6/#const_barmerge.lookahead_on) as the lookahead argument on historical bars. These calls are not suitable for script publications because they cause lookahead bias. See the [lookahead](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) section of the [Other timeframes and data](by-subject/pine-script-docs/general/pine-script-docs-concepts-other-timeframes-and-data.md) page for more information.
- Use the [Pine Profiler](by-subject/pine-script-docs/general/pine-script-docs-writing-profiling-and-optimization.md) to analyze the script’s runtime performance. If the script contains unnecessary loops or other inefficient calculations, consider optimizing them to help ensure efficiency and usability.
- Include minval, maxval, and options arguments in applicable input.*() calls to prevent users from supplying unintended [input](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) values. It is also helpful to include [runtime.error()](https://www.tradingview.com/pine-script-reference/v6/#fun_runtime.error) calls for other unintended use cases.
- Organize the source code, add helpful titles to inputs and plots, use readable names for identifiers, and include informative comments to make the code simpler to maintain and easier to understand. See the [Style guide](by-subject/pine-script-docs/general/pine-script-docs-writing-style-guide.md) page for more information.

## Source code (cont. 2)

- Document exported functions and types of [libraries](by-subject/pine-script-docs/general/pine-script-docs-concepts-libraries.md) with [compiler annotations](by-subject/pine-script-docs/general/pine-script-docs-language-script-structure.md). Annotation text is visible when hovering over an imported library’s identifiers or by using parameter hints. Additionally, the [description](by-subject/pine-script-docs/general/pine-script-docs-writing-publishing.md) field of the “Publish script” window automatically adds the text to exported code signatures.
- Use a meaningful, searchable title relating to the script’s purpose as the title argument of the [indicator()](https://www.tradingview.com/pine-script-reference/v6/#fun_indicator), [strategy()](https://www.tradingview.com/pine-script-reference/v6/#fun_strategy), or [library()](https://www.tradingview.com/pine-script-reference/v6/#fun_library) declaration statement. The title field of the “Publish script” window uses this text by default.
