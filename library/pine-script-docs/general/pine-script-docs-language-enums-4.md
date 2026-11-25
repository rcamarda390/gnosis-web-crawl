---
title: "Enums: Utilizing field titles"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/language/enums
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Enums: Utilizing field titles."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-language-enums.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-enums-3.md
  - by-subject/pine-script-docs/general/pine-script-docs-language-enums-5.md
---

# Enums

> Source: https://www.tradingview.com/pine-script-docs/language/enums · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Enums: Utilizing field titles.

## Utilizing field titles

The “string” titles of an enum’s fields allow programmers to add extra information to each member. These field titles appear within a dropdown input in the script’s “Settings/Inputs” tab when the script uses the [input.enum()](https://www.tradingview.com/pine-script-reference/v6/#fun_input.enum) function.

Scripts can also use enum field titles in their calculations and logic. To access the title of an enum member, use the [str.tostring()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.tostring) function on the member.

The following example combines the titles from members of two separate enums to create a ticker identifier for a data request. The script declares two enums, Exchange and Pair, whose fields represent exchange and currency pair names. It creates two [enum inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md) using these enums, and assigns their values to the exchangeInput and pairInput variables. The script uses [str.tostring()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.tostring) on those variables to retrieve the selected titles, and then [concatenates](by-subject/pine-script-docs/general/pine-script-docs-concepts-strings.md) the results to form the “Exchange:Symbol” pair for the [request.security()](https://www.tradingview.com/pine-script-reference/v6/#fun_request.security) call:

## Utilizing field titles (cont. 1)

```
//@version=6
indicator("Utilizing field titles demo")

//@enum An enumeration of cryptocurrency exchanges. All field titles are the same as the field names.
enum Exchange
    BINANCE
    BITSTAMP
    BITFINEX
    COINBASE
    KRAKEN

//@enum An enumeration of cryptocurrency pairs. All the field titles are the same as the field names.
enum Pair
    BTCUSD
    ETHUSD
    SOLUSD
    XRPUSD

//@variable An enumerator (member) of the `Exchange` enum.
Exchange exchangeInput = input.enum(Exchange.BINANCE, "Exchange")
//@variable An enumerator (member) of the `Pair` enum.
Pair pairInput = input.enum(Pair.BTCUSD, "Pair")

//@variable The exchange-symbol pair for the data request.
simple string symbol = str.tostring(exchangeInput) + ":" + str.tostring(pairInput)

// Plot the `close` value requested from the `symbol` context.
plot(request.security(symbol, timeframe.period, close), "Requested close", color.purple, 3)
```

Note that:
- None of the members of the Exchange or Pair enums have specified titles. Therefore, each field’s title is the “string” representation of its name, as shown by the script’s [enum inputs](by-subject/pine-script-docs/general/pine-script-docs-concepts-inputs.md).
- Calling the [str.tostring()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.tostring) function on an enum field is the only way to retrieve its title for additional calculations. The [str.format()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.format) and log.*() functions cannot accept enum members. To use a field’s title in a string formatting function, call [str.tostring()](https://www.tradingview.com/pine-script-reference/v6/#fun_str.tostring) on the field first, then pass the resulting “string” to the function.
