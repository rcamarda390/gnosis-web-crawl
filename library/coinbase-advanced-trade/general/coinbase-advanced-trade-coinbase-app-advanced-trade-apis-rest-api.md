---
title: "Advanced Trade REST Endpoints"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/rest-api
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Advanced Trade REST Endpoints."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-rest-api-2.md
---

# Advanced Trade REST Endpoints

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/rest-api · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Advanced Trade REST Endpoints.

> REST endpoints for Advanced Trade across spot, US derivatives, and Global Derivatives.
Public and private methods share one URL on each venue. Send a JWT on the request for private methods.
> [tab] Spot and US Derivatives
>
> > [card] [API Reference](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-accounts-list-accounts.md)
> >
> > Request schemas, parameters, and examples.
>
> > [card] OpenAPI spec
> >
> > Download the [OpenAPI spec](https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/advanced-trade-spec.yaml).
>
> ### URL
>
> https://api.coinbase.com/api/v3/brokerage
>
> Public and private methods both use this URL.
>
> ### Public
>
> Public market data for spot crypto and US futures.
>
> #### Endpoints
>
> | Endpoint | Description |
> | :- | :- |
> | [GET /time](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-public-get-server-time.md) | Server time |
> | [GET /market/product_book](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-public-get-public-product-book.md) | Public order book |
> | [GET /market/products](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-public-list-public-products.md) | Public product list |
> | [GET /market/products/\{product_id\}](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-public-get-public-product.md) | Public product |
> | [GET /market/products/\{product_id\}/candles](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-public-get-public-product-candles.md) | Public candles |
> | [GET /market/products/\{product_id\}/ticker](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-public-get-public-market-trades.md) | Public trades |
>
> #### Notes
>
> \* A JWT is not required.

## Advanced Trade REST Endpoints (continued 1)

> \* Public responses are cached for 1 second. For live data, use the [WebSocket](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-overview.md), send cache-control: no-cache, or call the private product endpoints.
>
> \*\*\*
>
> ### Private
>
> Orders, accounts, portfolios, converts, and US futures.
>
> #### Endpoints
>
> | Endpoint | Description |
> | :- | :- |
> | [GET /accounts](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-accounts-list-accounts.md) | The user's accounts |
> | [GET /accounts/\{account_uuid\}](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-accounts-get-account.md) | One account |
> | [POST /orders](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-orders-create-order.md) | Place an order |
> | [POST /orders/batch_cancel](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-orders-cancel-order.md) | Cancel orders |
> | [POST /orders/edit](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-orders-edit-order.md) | Edit an order |
> | [POST /orders/edit_preview](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-orders-edit-order-preview.md) | Preview an order edit |
> | [POST /orders/close_position](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-orders-close-position.md) | Close a position |
> | [GET /orders/historical/batch](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-orders-list-orders.md) | Order history |
> | [GET /orders/historical/fills](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-orders-list-fills.md) | Fill history |
> | [GET /orders/historical/\{order_id\}](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-orders-get-order.md) | One order |
> | [POST /orders/preview](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-orders-preview-orders-2.md) | Preview an order |
