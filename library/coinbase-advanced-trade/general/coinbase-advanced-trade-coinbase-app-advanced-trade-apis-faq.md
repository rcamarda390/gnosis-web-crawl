---
title: "Advanced Trade API FAQ"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/faq
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Advanced Trade API FAQ."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-faq-2.md
---

# Advanced Trade API FAQ

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/faq · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Advanced Trade API FAQ.

### What is Advanced Trade API?
[Advanced Trade REST API](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-rest-api.md) supports trading and order management, plus a [WebSocket protocol](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-overview.md) for real-time market data.
### What is Advanced Trade on Coinbase?
[Advanced Trade on Coinbase](https://www.coinbase.com/advanced-trade) offers:
\* Real-time order books and live trade history backed by a simple order process.
\* The same markets and liquidity as Coinbase Pro, the same volume-based fee structure.
\* Charts powered by TradingView with EMA, MA, MACD, RSI, Bollinger Brand, and drawing tools.
\* Access to Coinbase staking, Borrow, Wallet, and Coinbase Card using a single platform balance.
\* DeFi Rewards where you can earn up to 5% APY rewards on your USDC, ETH2, DAI, ALGO, ATOM, XTZ.
\* Enhanced security with 2FA, biometrics for mobile, FDIC-insured USD balances of up to \$250k, YubiKey for mobile, Coinbase Vault, and address whitelisting.
\* Availability on Coinbase.com and in the Coinbase mobile app.
### What has happened to Coinbase Pro?
Coinbase Pro has been disabled for use and all customers have been migrated as of December 1, 2023. This was accelerated from a prior announcement of Pro deprecation in 2024.
Unauthenticated Pro APIs are still available for customers with access, and the Exchange APIs (FIX, REST WebSocket) continue to be available to Exchange (Institutional) clients.
### Can I use my existing Coinbase Pro API keys to access Advanced Trade?
No, you cannot use existing Pro API keys to trade with Advanced Trade.
### How do I migrate from Pro APIs to Advanced Trade API?
If you are a developer, you must regenerate your API key and adjust your code implementation. If you are using a third party bot, you must regenerate your API keys and update them in the trading bot.
### What are the differences between Advanced Trade and Coinbase Exchange?

## Advanced Trade API FAQ (continued 1)

#### Advanced Trade
\* \*\*Target Users\*\*: Individual traders.
\* \*\*API Access\*\*: Offers REST API for trading and order management, along with WebSocket for real-time data.
\* \*\*Features and Tools\*\*: Includes real-time order books, live trade history, TradingView charts, staking, borrowing, and Coinbase Card integration.
\* \*\*Security\*\*: Enhanced security with 2FA, biometrics, FDIC-insured USD balances up to \$250k, YubiKey for mobile, Coinbase Vault, and address whitelisting.
\* \*\*API Keys\*\*: Uses CDP API Keys, which can be obtained from the Coinbase Developer Platform (CDP).
\* \*\*Availability\*\*: Accessible on Coinbase.com and the Coinbase mobile app.
#### Coinbase Exchange
\* \*\*Target Users\*\*: Institutional clients and high-volume traders.
\* \*\*API Access\*\*: Provides FIX, REST, and WebSocket APIs specifically for institutional clients.
\* \*\*Features and Tools\*\*: Focuses on high-volume trading with tools tailored for institutional needs, including advanced order types and market data.
\* \*\*Security\*\*: Institutional-grade security protocols.
\* \*\*API Keys\*\*: Requires a Coinbase Exchange Account to obtain API keys.
\* \*\*Availability\*\*: Designed for high-volume trading and integration with institutional trading systems.
By understanding these differences, you can choose the platform that best suits your trading needs, whether you are an individual trader looking for a comprehensive trading experience with Advanced Trade or an institutional client needing robust tools for high-volume trading with Coinbase Exchange.
### Can I continue to access the FIX API?
Due to low use among retail users, the FIX API is not supported on Coinbase Advanced Trade.
### Why am I receiving an UNKNOWN_FAILURE_REASON when placing an order?
