---
title: "Advanced Trade REST Endpoints: Advanced Trade REST Endpoints (continued 4)"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/rest-api
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Advanced Trade REST Endpoints: Advanced Trade REST Endpoints (continued 4)."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-rest-api.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-rest-api-2.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-rest-api-4.md
---

# Advanced Trade REST Endpoints

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/rest-api · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Advanced Trade REST Endpoints: Advanced Trade REST Endpoints (continued 4).

## Advanced Trade REST Endpoints (continued 4)

> | [GET /payment_methods](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-payment-methods-list-payment-methods.md) | Payment methods |
> | [GET /payment_methods/\{payment_method_id\}](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-payment-methods-get-payment-method.md) | One payment method |
> | [GET /key_permissions](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-data-api-get-api-key-permissions.md) | API key permissions |
> | [GET /intx/portfolio/\{portfolio_uuid\}](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-perpetuals-get-perpetuals-portfolio-summary.md) | INTX portfolio summary (retired) |
> | [GET /intx/positions/\{portfolio_uuid\}](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-perpetuals-list-perpetuals-positions.md) | INTX positions (retired) |
> | [GET /intx/positions/\{portfolio_uuid\}/\{symbol\}](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-perpetuals-get-perpetuals-position.md) | One INTX position (retired) |
> | [GET /intx/balances/\{portfolio_uuid\}](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-perpetuals-get-portfolio-balances.md) | INTX balances (retired) |
> | [POST /intx/multi_asset_collateral](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-perpetuals-opt-in-or-out.md) | INTX multi-asset collateral (retired) |
> | [POST /intx/allocate](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-perpetuals-allocate-portfolio.md) | Allocate to an INTX portfolio (retired) |
>
> #### Notes
>
> \* Same URL as the public methods. A CDP JWT is required. See [API key authentication](https://docs.cdp.coinbase.com/coinbase-app/authentication-authorization/api-key-authentication.md).
> \* Endpoints require view, trade, or transfer on the key, depending on the call.

## Advanced Trade REST Endpoints (continued 5)

> \* /intx/\* endpoints are retired. INTX perpetuals trading ended on October 1, 2026, and international derivatives now trade on the Global Derivatives gateway. The read endpoints stay available for pre-migration INTX history for a limited period. See the [Migration Overview](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-overview.md).
> [tab] Global Derivatives
>
> > [card] [API Reference](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-introduction.md)
> >
> > Hosts, specs, and the Global Derivatives method playground.
>
> > [card] OpenAPI spec
> >
> > Download the [OpenAPI spec](https://docs.cdp.coinbase.com/api-reference/coinbase-deribit-app-api/adv-starbase-openapi.json).
>
> ### URL
>
> https://drb.coinbase.com/api/v2
>
> Public and private methods both use this URL. JSON-RPC 2.0 over HTTP.
>
> ### Public
>
> Public market data for options, futures, and perpetuals.
>
> #### Endpoints
>
> | Endpoint | Description |
> | :- | :- |
> | public/auth | Exchange a CDP JWT for an access token |
> | public/get_announcements | Platform notices |
> | public/get_block_rfq_trades | Public Block RFQ trades |
> | public/get_book_summary_by_currency | Book summary for a currency |
> | public/get_book_summary_by_instrument | Book summary for one instrument |
> | public/get_combo_details | One combo's structure and state |
> | public/get_combo_ids | Available combo IDs |
> | public/get_combos | Active combos for a currency |
> | public/get_contract_size | Contract size for an instrument |
> | public/get_currencies | Supported currencies |
> | public/get_delivery_prices | Historical delivery prices for an index |
> | public/get_expirations | Expiration timestamps |
> | public/get_funding_chart_data | Funding-rate chart for a perpetual |
> | public/get_funding_rate_history | Hourly funding-rate history |
> | public/get_funding_rate_value | Funding rate over a period |
