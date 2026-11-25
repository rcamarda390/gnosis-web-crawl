---
title: "pine-script-docs errors--CE10117: Shrinking or removing embedded data (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/errors/CE10117
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use pine-script-docs errors--CE10117: Shrinking or removing embedded data (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117-9.md
  - by-subject/pine-script-docs/general/pine-script-docs-errors-ce10117-11.md
---

# pine-script-docs errors--CE10117

> Source: https://www.tradingview.com/pine-script-docs/errors/CE10117 · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use pine-script-docs errors--CE10117: Shrinking or removing embedded data (cont. 2).

## Shrinking or removing embedded data (cont. 2)

The following example script calculates a weighted moving average with custom precomputed weights. The script uses a single [array.from()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.from) call with multiple literal “float” arguments to create an array of weights. It populates a single-row [matrix](by-subject/pine-script-docs/general/pine-script-docs-language-matrices.md) with the array’s elements, calls the [matrix.mult()](https://www.tradingview.com/pine-script-reference/v6/#fun_matrix.mult) method to calculate a weighted sum, then divides the result by the sum of the weights to compute the moving average. The [array.from()](https://www.tradingview.com/pine-script-reference/v6/#fun_array.from) call in this script significantly increases the size of the compiled code, because each literal value used as an argument is embedded directly into the IL translation. Adding multiple similar calls to this script can easily cause the “too many tokens” error:
