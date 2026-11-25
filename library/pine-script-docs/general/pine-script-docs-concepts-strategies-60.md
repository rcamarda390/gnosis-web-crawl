---
title: "Strategies: Margin and leverage (cont. 2)"
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/concepts/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: Margin and leverage (cont. 2)."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-59.md
  - by-subject/pine-script-docs/general/pine-script-docs-concepts-strategies-61.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/concepts/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: Margin and leverage (cont. 2).

## Margin and leverage (cont. 2)

To simulate this process in strategies, the broker emulator generates margin call events if a strategy’s available funds fall below the required margin percentage. Each time that a margin call event occurs, the emulator immediately liquidates four times the number of contracts/shares/lots/units required to cover the loss to help prevent continuous margin calls across subsequent bars. The emulator uses the following algorithm to determine the liquidated quantity for each event:
1. Calculate the amount of capital spent on the position: Money Spent = Quantity * Entry Price
1. Calculate the Market Value of Security (MVS): MVS = Position Size * Current Price
1. Calculate the Open Profit as the difference between MVS and Money Spent. If the position is short, multiply this value by -1.
1. Calculate the strategy’s equity value: Equity = Initial Capital + Net Profit + Open Profit
1. Calculate the margin ratio: Margin Ratio = Margin Percent / 100
1. Calculate the margin value, which is the cash required to cover the hypothetical account’s portion of the position: Margin = MVS * Margin Ratio
1. Calculate the strategy’s available funds: Available Funds = Equity - Margin
1. Calculate the total amount of money lost: Loss = Available Funds / Margin Ratio
1. Calculate the number of contracts/shares/lots/units the account must liquidate to cover the loss, truncated to the same decimal precision as the minimum position size for the current instrument: Cover Amount = TRUNCATE(Loss / Current Price).
1. Multiply the quantity required to cover the loss by four to determine the margin call size: Margin Call Size = Cover Amount * 4

## Margin and leverage (cont. 3)

NoteA short trade typically entails borrowing shares from a broker to sell them at the current market price, then buying the shares back at a different price and returning them to the lender. The trade thus produces a profit if the trader purchases the shares at a lower price, or a loss if they purchase the shares at a higher price. Consequently, unlike long trades, short trades carry the risk of uncapped losses, because there is no definite limit on how far an instrument’s price can rise. Therefore, short trades in a strategy that uses any nonzero margin are subject to forced liquidation from margin call events, even if the margin_short argument is 100 or the “Short leverage” input value is 1.

To examine the above calculations in detail, the following example applies the [Supertrend Strategy](https://www.tradingview.com/support/solutions/43000645068/) built-in script to a daily “NASDAQ:TSLA” chart. In the strategy’s properties, we set the order size to 300% of equity, and we set the strategy’s long leverage to 4. On the chart below, the strategy opens a long trade, then the broker emulator triggers margin call event a few bars later:

In the above image, the script enters the long position at the bar’s opening price on 16 Sep 2010. The strategy purchases 682,438 shares (Position Size) at 4.43 USD (Entry Price) using 25% margin. Then, on 23 Sep 2010, when the price drops to 3.9 USD (Current Price), the emulator triggers the margin call event and forcibly liquidates 111,052 shares. The calculations below explain how the broker emulator determines the liquidation quantity for this event:
