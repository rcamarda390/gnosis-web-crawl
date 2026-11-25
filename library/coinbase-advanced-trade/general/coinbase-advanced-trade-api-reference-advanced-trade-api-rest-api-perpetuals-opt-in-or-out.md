---
title: "Opt In or Out of Multi Asset Collateral"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/perpetuals/opt-in-or-out
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Opt In or Out of Multi Asset Collateral."
relates_to:
---

# Opt In or Out of Multi Asset Collateral

> Source: https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/perpetuals/opt-in-or-out · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Opt In or Out of Multi Asset Collateral.

> Enable or Disable Multi Asset Collateral for a given Portfolio
> [!WARNING]
>
> \*\*Retired.\*\* INTX perpetuals trading through the Advanced Trade API ended on October 1, 2026. International derivatives now trade on the [Deribit-powered derivatives gateway](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-overview.md). See the [Migration Overview](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-overview.md).

## OpenAPI

````yaml POST /api/v3/brokerage/intx/multi_asset_collateral
openapi: 3.1.0
info:
title: Coinbase Advanced Trade API
version: '0.1'
servers:
- url: https://api.coinbase.com
security:
- ApiKey: []
- OAuth2: []
paths:
/api/v3/brokerage/intx/multi_asset_collateral:
post:
tags:
- Perpetuals
summary: Opt In or Out of Multi Asset Collateral
description: Enable or Disable Multi Asset Collateral for a given Portfolio
operationId: RetailBrokerageApi_IntxMultiAssetCollateral
requestBody:
content:
application/json:
schema:
$ref: >-
#/components/schemas/coinbase.retail.rest.proxy.intx.MultiAssetCollateralRequest
required: true
responses:
'200':
description: A successful response.
content:
application/json:
schema:
$ref: >-
#/components/schemas/coinbase.retail.rest.proxy.intx.MultiAssetCollateralResponse
text/event-stream:
schema:
$ref: >-
#/components/schemas/coinbase.retail.rest.proxy.intx.MultiAssetCollateralResponse
default:
description: An unexpected error response.
content:
application/json:
schema:
$ref: '#/components/schemas/grpc.gateway.runtime.Error'
text/event-stream:
schema:
$ref: '#/components/schemas/grpc.gateway.runtime.Error'
security:
- ApiKey:
- trade
- OAuth2:
- wallet:buys:create
components:
schemas:
coinbase.retail.rest.proxy.intx.MultiAssetCollateralRequest:
type: object
properties:
portfolio_uuid:
type: string
description: The portfolio UUID.
multi_asset_collateral_enabled:
type: boolean
description: Enable or disable Multi Asset Collateral.
title: Multi Asset Collateral
coinbase.retail.rest.proxy.intx.MultiAssetCollateralResponse:
type: object
properties:
multi_asset_collateral_enabled:
type: boolean
grpc.gateway.runtime.Error:
type: object
properties:
error:
type: string
code:
type: integer
format: int32
message:
type: string
details:
type: array
items:
type: object
additionalProperties: true
securitySchemes:
ApiKey:
type: http
scheme: bearer
bearerFormat: JWT
description: >-
A bearer token signed using your API Key Secret, see [Creating API
Keys](/coinbase-app/authentication-authorization/api-key-authentication)
section of our docs for more information. See [Scope &
Permissions](/coinbase-app/advanced-trade-apis/rest-scopes) for the
permission each endpoint requires.
OAuth2:
type: oauth2
description: >-
An OAuth 2.0 access token from the Coinbase App OAuth2 flow. See [Scope
& Permissions](/coinbase-app/advanced-trade-apis/rest-scopes) for the
scope each endpoint requires.
flows:
authorizationCode:
authorizationUrl: https://login.coinbase.com/oauth2/auth
tokenUrl: https://login.coinbase.com/oauth2/token
scopes:
wallet:user:read: View your account information.
wallet:user:update: Update your account information.
wallet:accounts:read: View your accounts.
wallet:buys:create: Place, edit, and cancel orders.
wallet:trades:read: View your cryptocurrency conversions.
wallet:trades:create: Convert cryptocurrencies.
wallet:transactions:read: View your transactions.
wallet:transactions:transfer: Transfer funds between accounts.
wallet:payment-methods:read: View your payment methods.
````
