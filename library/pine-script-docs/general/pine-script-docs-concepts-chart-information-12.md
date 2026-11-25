---
title: "Chart information: Symbol information (cont. 5)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/chart-information
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Chart information: Symbol information (cont. 5)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-11.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-13.md
---

# Chart information

> Source: https://www.tradingview.com/pine-script-docs/concepts/chart-information · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Chart information: Symbol information (cont. 5).

## Symbol information (cont. 5)

- [syminfo.minmove](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.minmove): Stores a whole number for calculating the smallest increment by which the instrument’s prices change. It is the numerator of the [syminfo.mintick](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.mintick) formula: syminfo.mintick = syminfo.minmove / syminfo.pricescale.
- [syminfo.pricescale](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.pricescale): Stores a whole number for calculating the smallest increment by which the instrument’s prices change. It is the denominator of the [syminfo.mintick](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.mintick) formula: syminfo.mintick = syminfo.minmove / syminfo.pricescale.
- [syminfo.mintick](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.mintick): Stores the dataset’s minimum tick size, i.e., the smallest increment by which the instrument’s recorded prices change. For example, the value is 0.00001 for the OANDA:EURUSD pair, 0.01 for NASDAQ:AAPL stock, and 0.25 for CME_MINI_DL:ES1! futures.
- [syminfo.pointvalue](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.pointvalue): Stores the instrument’s point value, which represents a multiplier of the instrument’s price for determining the value of a single contract. For most instruments, the variable’s value is typically 1, which means the instrument’s price directly represents the value of a contract, share, etc. However, for some futures instruments, the price on the chart represents the value per index point or unit of the underlying commodity. For example, the point value for COMEX:GC1! futures is 100, because the standard size of a single contract is 100 troy ounces of gold. Therefore, the cost of purchasing one contract is 100 times the price on the chart.

## Symbol information (cont. 6)

- [syminfo.type](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.type): Stores a string representing the instrument’s type. Possible values include "stock", "futures", "index", "forex", "crypto", "fund", "dr", "cfd", "bond", "warrant", "structured", and "right".
- [syminfo.volumetype](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.volumetype): Stores a string indicating the type of volume reported for the instrument. Possible values include "base", "quote", "tick", and "n/a".
- [syminfo.sector](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.sector): Stores a string representing the sector associated with the underlying instrument, or an empty string if there is no associated sector. The sector refers to a broad classification of the associated economy. For example, the value is "Electronic Technology" for NASDAQ:AAPL, "Technology Services" for NYSE:IBM, and "Miscellaneous" for AMEX:SPY.
- [syminfo.industry](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.industry): Stores a string representing the industry associated with the underlying instrument, or an empty string if there is no associated industry. The industry associated with an instrument refers to a subset of the corresponding sector. For example, the value is "Telecommunications Equipment" for NASDAQ:AAPL, "Information Technology Services" for NYSE:IBM, "Investment Trusts/Mutual Funds" for AMEX:SPY, and "" for SP:SPX.
- [syminfo.recommendations_buy](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.recommendations_buy): Stores the total number of analysts who gave the current instrument a “Buy” rating.
- [syminfo.recommendations_buy_strong](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.recommendations_buy_strong): Stores the total number of analysts who gave the current instrument a “Strong Buy” rating.
