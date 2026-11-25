---
title: "Release notes: February 2024"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/release-notes
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Release notes: February 2024."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-19.md
  - by-subject/pine-script-docs/general/pine-script-docs-release-notes-21.md
---

# Release notes

> Source: https://www.tradingview.com/pine-script-docs/release-notes · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Release notes: February 2024.

## February 2024

We've added two new functions for working with strings:
- [str.repeat()](https://www.tradingview.com/pine-script-reference/v5/#fun_str.repeat) - Constructs a new string containing the source string repeated a specified number of times with a separator injected between each repeated instance.
- [str.trim()](https://www.tradingview.com/pine-script-reference/v5/#fun_str.trim) - Constructs a new string with all consecutive whitespaces and other control characters removed from the left and right of the source string.

The [request.financial()](https://www.tradingview.com/pine-script-reference/v5/#fun_request.financial) function now accepts “D” as a period argument, allowing scripts to request available daily financial data.

For example:

```
//@version=5
indicator("Daily financial data demo")

//@variable The daily Premium/Discount to Net Asset Value for "AMEX:SPY"
float f1 = request.financial("AMEX:SPY", "NAV", "D")
plot(f1)
```

The strategy.* namespace features a new variable for monitoring available capital in a strategy's simulation:
- [strategy.opentrades.capital_held](https://www.tradingview.com/pine-script-reference/v5/#var_strategy.opentrades.capital_held) - Returns the capital amount currently held by open trades.

## January 2024

The syminfo.* namespace features new built-in variables:

Syminfo:
- [syminfo.employees](https://www.tradingview.com/pine-script-reference/v5/#var_syminfo.employees) - The number of employees the company has.
- [syminfo.shareholders](https://www.tradingview.com/pine-script-reference/v5/#var_syminfo.shareholders) - The number of shareholders the company has.
- [syminfo.shares_outstanding_float](https://www.tradingview.com/pine-script-reference/v5/#var_syminfo.shares_outstanding_float) - The total number of shares outstanding a company has available, excluding any of its restricted shares.
- [syminfo.shares_outstanding_total](https://www.tradingview.com/pine-script-reference/v5/#var_syminfo.shares_outstanding_total) - The total number of shares outstanding a company has available, including restricted shares held by insiders, major shareholders, and employees.

## January 2024 (cont. 1)

Target price:
- [syminfo.target_price_average](https://www.tradingview.com/pine-script-reference/v5/#var_syminfo.target_price_average) - The average of the last yearly price targets for the symbol predicted by analysts.
- [syminfo.target_price_date](https://www.tradingview.com/pine-script-reference/v5/#var_syminfo.target_price_date) - The starting date of the last price target prediction for the current symbol.
- [syminfo.target_price_estimates](https://www.tradingview.com/pine-script-reference/v5/#var_syminfo.target_price_estimates) - The latest total number of price target predictions for the current symbol.
- [syminfo.target_price_high](https://www.tradingview.com/pine-script-reference/v5/#var_syminfo.target_price_high) - The last highest yearly price target for the symbol predicted by analysts.
- [syminfo.target_price_low](https://www.tradingview.com/pine-script-reference/v5/#var_syminfo.target_price_low) - The last lowest yearly price target for the symbol predicted by analysts.
- [syminfo.target_price_median](https://www.tradingview.com/pine-script-reference/v5/#var_syminfo.target_price_median) - The median of the last yearly price targets for the symbol predicted by analysts.
