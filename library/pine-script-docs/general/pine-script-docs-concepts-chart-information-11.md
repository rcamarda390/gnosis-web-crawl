---
title: "Chart information: Symbol information (cont. 3)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/chart-information
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Chart information: Symbol information (cont. 3)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-10.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information-12.md
---

# Chart information

> Source: https://www.tradingview.com/pine-script-docs/concepts/chart-information · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Chart information: Symbol information (cont. 3).

## Symbol information (cont. 3)

- [syminfo.timezone](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.timezone): Stores a string representing the dataset’s exchange time zone in the [IANA time zone database](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones) format. For example, the value is "America/New_York" for stocks traded on the NASDAQ exchange. See the [Time zone strings](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) section of the [Time](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) page to learn more about IANA identifiers.
- [syminfo.session](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.session): Stores a string representing the dataset’s session setting. See the [Session information](by-subject/pine-script-docs/general/pine-script-docs-concepts-chart-information.md) section above for more information.
- [syminfo.current_contract](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.current_contract): Stores the “string” ticker identifier of the underlying contract if the current symbol refers to a continuous futures dataset, and an empty string otherwise.
- [syminfo.description](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.description): Stores a string containing the description or extended name of the current instrument or dataset.
- [syminfo.employees](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.employees): Stores the issuing company’s reported number of employees if the current symbol refers to a stock, and [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) otherwise.
- [syminfo.shareholders](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.shareholders): Stores an “int” value representing the total number of reported shareholders if the current instrument is a stock, and [na](https://www.tradingview.com/pine-script-reference/v6/#var_na) otherwise.

## Symbol information (cont. 4)

- [syminfo.shares_outstanding_float](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.shares_outstanding_float): Stores the total reported number of outstanding shares, excluding any restricted shares, if the symbol refers to a stock. For other symbols, the value is [na](https://www.tradingview.com/pine-script-reference/v6/#var_na).
- [syminfo.shares_outstanding_total](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.shares_outstanding_total): Stores the total reported number of outstanding shares, including restricted shares held by insiders, major shareholders, and employees, if the symbol refers to a stock. For other symbols, the value is [na](https://www.tradingview.com/pine-script-reference/v6/#var_na).
- [syminfo.expiration_date](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.expiration_date): Stores an “int” [UNIX timestamp](by-subject/pine-script-docs/general/pine-script-docs-concepts-time.md) representing the start of the last day of the current contract if the symbol refers to a non-continuous futures dataset. On other datasets, the value is [na](https://www.tradingview.com/pine-script-reference/v6/#var_na).
- [syminfo.isin](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.isin): Holds a string representing the International Securities Identification Number (ISIN) for the underlying instrument, or an empty string if no ISIN information is available for the instrument.
- [syminfo.mincontract](https://www.tradingview.com/pine-script-reference/v6/#var_syminfo.mincontract): Stores a “float” value representing the minimum number of contracts/lots/shares/units required for a trade, as set by the exchange. For many instruments, the value is 1. Additionally, note that the value is 1 if the symbol does not refer to a tradable instrument.
