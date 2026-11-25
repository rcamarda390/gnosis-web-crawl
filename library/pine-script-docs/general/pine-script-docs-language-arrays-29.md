---
title: "Arrays: Searching arrays (cont. 1)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/arrays
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Arrays: Searching arrays (cont. 1)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-28.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-arrays-30.md
---

# Arrays

> Source: https://www.tradingview.com/pine-script-docs/language/arrays · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Arrays: Searching arrays (cont. 1).

## Searching arrays (cont. 1)

We can also perform a binary search on an array but note that performing a binary search on an array means that the array will first need to be sorted in ascending order only. The [array.binary_search()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.binary_search) function will return the value's index if it was found or -1 if it wasn't. If we want to always return an existing index from the array even if our chosen value wasn't found, then we can use one of the other binary search functions available. The [array.binary_search_leftmost()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.binary_search_leftmost) function, which returns an index if the value was found or the first index to the left where the value would be found. The [array.binary_search_rightmost()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.binary_search_rightmost) function is almost identical and returns an index if the value was found or the first index to the right where the value would be found.

NoticeSearch functions like [array.indexof()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.indexof) and [array.binary_search()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.binary_search) return an array index if the requested element is found, or -1 if it’s not present. Note that these functions only return positive indices, while other functions like [array.get()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.get) accept both positive and [negative indices](by-subject/pine-script-docs/general/pine-script-docs-language-arrays.md). Ensure that scripts do not misconstrue a search function’s returned -1 result as a negative index in their subsequent logic.

## Error handling

Malformed array.*() call syntax in Pine scripts will cause the usual compiler error messages to appear in Pine Editor's console, at the bottom of the window, when you save a script. Refer to the Pine Script [v6 Reference Manual](https://www.tradingview.com/pine-script-reference/v6/) when in doubt regarding the exact syntax of function calls.

Scripts using arrays can also throw runtime errors, which appear as an exclamation mark next to the indicator's name on the chart. We discuss some of the most common runtime errors in this section.
