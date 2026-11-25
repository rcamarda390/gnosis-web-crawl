---
title: "Strategies: On this page["
category: general
audience: agent
tags: ["pine-script-docs"]
source_url: https://www.tradingview.com/pine-script-docs/faq/strategies
last_reviewed: 2026-11-25
verified_against: "TradingView Pine Script v6 user manual snapshot 2026-10-26"
task: "Use Strategies: On this page[."
relates_to:
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-31.md
  - by-subject/pine-script-docs/general/pine-script-docs-faq-strategies-33.md
---

# Strategies

> Source: https://www.tradingview.com/pine-script-docs/faq/strategies · Verified against: TradingView Pine Script v6 user manual snapshot 2026-10-26 · Last reviewed: 2026-11-25 · Task: Use Strategies: On this page[.

## On this page[

- Overview](#strategies)[
- Strategy basics](#strategy-basics)[
- How can I turn my indicator into a strategy?](#how-can-i-turn-my-indicator-into-a-strategy)[
- How do I set a basic stop-loss order?](#how-do-i-set-a-basic-stop-loss-order)[
- How do I set an advanced stop-loss order?](#how-do-i-set-an-advanced-stop-loss-order)[
- How can I save the entry price in a strategy?](#how-can-i-save-the-entry-price-in-a-strategy)[
- How do I filter trades by a date or time range?](#how-do-i-filter-trades-by-a-date-or-time-range)[
- Order execution and management](#order-execution-and-management)[
- Why are my orders executed on the bar following my triggers?](#why-are-my-orders-executed-on-the-bar-following-my-triggers)[
- How can I use multiple take-profit levels to close a position?](#how-can-i-use-multiple-take-profit-levels-to-close-a-position)[
- Multiple strategy.exit() functions](#multiple-strategyexit-functions)[
- Using strategy.oca.reduce](#using-strategyocareduce)[
- How can I execute a trade partway through a bar?](#how-can-i-execute-a-trade-partway-through-a-bar)[
- Using calc_on_every_tick](#using-calc_on_every_tick)[
- Using predefined prices](#using-predefined-prices)[
- How can I exit a trade in the same bar as it opens?](#how-can-i-exit-a-trade-in-the-same-bar-as-it-opens)[
- Specifying exit prices](#specifying-exit-prices)[
- Using a market order at bar close](#using-a-market-order-at-bar-close)[
- Advanced order types and conditions](#advanced-order-types-and-conditions)[
- How can I set stop-loss and take-profit levels as a percentage from my entry point?](#how-can-i-set-stop-loss-and-take-profit-levels-as-a-percentage-from-my-entry-point)[
- Using calc_on_order_fills](#using-calc_on_order_fills)[
- Using predefined prices](#using-predefined-prices-1)[
- How do I move my stop-loss order to breakeven?](#how-do-i-move-my-stop-loss-order-to-breakeven)[
- How do I place a trailing stop loss?](#how-do-i-place-a-trailing-stop-loss)[

## On this page[ (cont. 1)

- Using built-in trailing stop functionality](#using-built-in-trailing-stop-functionality)[
- Coding a custom trailing stop](#coding-a-custom-trailing-stop)[
- How can I set a time-based condition to close out a position?](#how-can-i-set-a-time-based-condition-to-close-out-a-position)[
- How can I configure a bracket order with a specific risk-to-reward (R:R) ratio?](#how-can-i-configure-a-bracket-order-with-a-specific-risk-to-reward-rr-ratio)[
- How can I risk a fixed percentage of my equity per trade?](#how-can-i-risk-a-fixed-percentage-of-my-equity-per-trade)[
- Strategy optimization and testing](#strategy-optimization-and-testing)[
- Why did my trade results change dramatically overnight?](#why-did-my-trade-results-change-dramatically-overnight)[
- Why is backtesting on Heikin Ashi and other non-standard charts not recommended?](#why-is-backtesting-on-heikin-ashi-and-other-non-standard-charts-not-recommended)[
- How can I backtest deeper into history?](#how-can-i-backtest-deeper-into-history)[
- How can I backtest multiple symbols?](#how-can-i-backtest-multiple-symbols)[
- Advanced features and integration](#advanced-features-and-integration)[
- Can my strategy script place orders with TradingView brokers?](#can-my-strategy-script-place-orders-with-tradingview-brokers)[
- How can I add a time delay between orders?](#how-can-i-add-a-time-delay-between-orders)[
- How can I calculate custom statistics in a strategy?](#how-can-i-calculate-custom-statistics-in-a-strategy)[
- How do I incorporate leverage into my strategy?](#how-do-i-incorporate-leverage-into-my-strategy)[
- Can you hedge in a Pine Script strategy?](#can-you-hedge-in-a-pine-script-strategy)[
- Can I connect my strategies to my paper trading account?](#can-i-connect-my-strategies-to-my-paper-trading-account)[
- Troubleshooting and specific issues](#troubleshooting-and-specific-issues)[
