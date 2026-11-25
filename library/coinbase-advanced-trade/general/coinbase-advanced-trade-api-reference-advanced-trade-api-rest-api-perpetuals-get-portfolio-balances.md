---
title: "Get Portfolios Balances"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/perpetuals/get-portfolio-balances
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Get Portfolios Balances."
relates_to:
---

# Get Portfolios Balances

> Source: https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/perpetuals/get-portfolio-balances · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Get Portfolios Balances.

> Get a list of asset balances on Intx for a given Portfolio
> [!WARNING]
>
> \*\*Retired.\*\* INTX perpetuals trading through the Advanced Trade API ended on October 1, 2026. International derivatives now trade on the [Deribit-powered derivatives gateway](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-overview.md). See the [Migration Overview](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-overview.md).

## OpenAPI

````yaml GET /api/v3/brokerage/intx/balances/{portfolio_uuid}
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
/api/v3/brokerage/intx/balances/{portfolio_uuid}:
get:
tags:
- Perpetuals
summary: Get Portfolios Balances
description: Get a list of asset balances on Intx for a given Portfolio
operationId: RetailBrokerageApi_GetIntxBalances
parameters:
- name: portfolio_uuid
in: path
required: true
schema:
type: string
responses:
'200':
description: A successful response.
content:
application/json:
schema:
$ref: >-
#/components/schemas/coinbase.intx_common.GetBalanceSummaryResponse
text/event-stream:
schema:
$ref: >-
#/components/schemas/coinbase.intx_common.GetBalanceSummaryResponse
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
- view
- OAuth2:
- wallet:transactions:read
components:
schemas:
coinbase.intx_common.GetBalanceSummaryResponse:
type: object
properties:
portfolio_balances:
type: array
items:
$ref: '#/components/schemas/coinbase.intx_common.PortfolioBalance'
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
coinbase.intx_common.PortfolioBalance:
type: object
properties:
portfolio_uuid:
type: string
balances:
type: array
items:
$ref: '#/components/schemas/coinbase.intx_common.Balance'
is_margin_limit_reached:
type: boolean
coinbase.intx_common.Balance:
type: object
properties:
asset:
allOf:
- $ref: '#/components/schemas/coinbase.intx_common.Asset'
quantity:
type: string
hold:
type: string
transfer_hold:
type: string
collateral_value:
type: string
collateral_weight:
type: string
max_withdraw_amount:
type: string
loan:
type: string
loan_collateral_requirement_usd:
type: string
pledged_quantity:
type: string
max_portfolio_transfer_amount:
type: string
coinbase.intx_common.Asset:
type: object
properties:
asset_id:
type: string
asset_uuid:
type: string
asset_name:
type: string
status:
type: string
collateral_weight:
type: string
account_collateral_limit:
type: string
ecosystem_collateral_limit_breached:
type: boolean
asset_icon_url:
type: string
supported_networks_enabled:
type: boolean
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
