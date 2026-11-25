---
title: "Advanced Trade Scope & Permissions"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/rest-scopes
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Advanced Trade Scope & Permissions."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-rest-scopes-2.md
---

# Advanced Trade Scope & Permissions

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/rest-scopes · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Advanced Trade Scope & Permissions.

> Per-endpoint OAuth and API key scopes for Advanced Trade REST.
A CDP API key needs view, trade, or transfer. An OAuth token needs the OAuth scope listed for that endpoint. Public methods need neither. On Global Derivatives, public/auth takes a CDP JWT (or OAuth token) in the request to mint the access token — it does not need a key scope.
> [tab] Spot and US Derivatives
>
> | Endpoint | OAuth 2.0 Scope | API Key Scope |
> | :- | :- | :- |
> | GET /accounts | wallet:accounts:read | view |
> | GET /accounts/\{account\_uuid} | wallet:accounts:read | view |
> | POST /orders | wallet:buys:create | trade |
> | POST /orders/batch\_cancel | wallet:buys:create | trade |
> | POST /orders/edit | wallet:buys:create | trade |
> | POST /orders/edit\_preview | wallet:buys:create | view |
> | POST /orders/close\_position | wallet:buys:create or wallet:transactions:read | trade |
> | GET /orders/historical/batch | wallet:transactions:read | view |
> | GET /orders/historical/fills | wallet:transactions:read | view |
> | GET /orders/historical/\{order\_id} | wallet:transactions:read | view |
> | POST /orders/preview | wallet:buys:create | view |
> | GET /best\_bid\_ask | wallet:user:read | view |
> | GET /product\_book | wallet:user:read | view |
> | GET /products | wallet:user:read | view |
> | GET /products/\{product\_id} | wallet:user:read | view |
> | GET /products/\{product\_id}/candles | wallet:user:read | view |
> | GET /products/\{product\_id}/ticker | wallet:user:read | view |
> | GET /transaction\_summary | wallet:transactions:read | view |
> | POST /convert/quote | wallet:trades:create | trade |
> | POST /convert/trade/\{trade\_id} | wallet:trades:create | trade |
> | GET /convert/trade/\{trade\_id} | wallet:trades:read | view |
> | GET /portfolios | wallet:accounts:read | view |
> | POST /portfolios | wallet:user:update | trade |
> | POST /portfolios/move\_funds | wallet:transactions:transfer | transfer |

## Advanced Trade Scope & Permissions (continued 1)

> | GET /portfolios/\{portfolio\_uuid} | wallet:accounts:read | view |
> | DELETE /portfolios/\{portfolio\_uuid} | wallet:accounts:read | trade |
> | PUT /portfolios/\{portfolio\_uuid} | wallet:user:update | trade |
> | GET /cfm/balance\_summary | wallet:transactions:read | view |
> | GET /cfm/positions | wallet:transactions:read | view |
> | GET /cfm/positions/\{product\_id} | wallet:transactions:read | view |
> | POST /cfm/sweeps/schedule | wallet:transactions:transfer | transfer |
> | GET /cfm/sweeps | wallet:transactions:read | view |
> | DELETE /cfm/sweeps | wallet:transactions:transfer | transfer |
> | GET /cfm/intraday/margin\_setting | wallet:user:read | view |
> | POST /cfm/intraday/margin\_setting | wallet:user:update | trade |
> | GET /cfm/intraday/current\_margin\_window | wallet:user:read | view |
> | GET /payment\_methods | wallet:payment-methods:read | view |
> | GET /payment\_methods/\{payment\_method\_id} | wallet:payment-methods:read | view |
> | GET /key\_permissions | — | view |
> | GET /intx/portfolio/\{portfolio\_uuid} | wallet:transactions:read | view |
> | GET /intx/positions/\{portfolio\_uuid} | wallet:transactions:read | view |
> | GET /intx/positions/\{portfolio\_uuid}/\{symbol} | wallet:transactions:read | view |
> | GET /intx/balances/\{portfolio\_uuid} | wallet:transactions:read | view |
> | POST /intx/multi\_asset\_collateral | wallet:buys:create | trade |
> | POST /intx/allocate | wallet:transactions:transfer | transfer |
> [tab] Global Derivatives
>
> | Endpoint | OAuth 2.0 Scope | API Key Scope |
> | :- | :- | :- |
> | private/buy | wallet:buys:create | trade |
> | private/sell | wallet:buys:create | trade |
> | private/edit | wallet:buys:create | trade |
> | private/edit\_by\_label | wallet:buys:create | trade |
> | private/cancel | wallet:buys:create | trade |
> | private/cancel\_by\_label | wallet:buys:create | trade |
> | private/cancel\_all | wallet:buys:create | trade |
