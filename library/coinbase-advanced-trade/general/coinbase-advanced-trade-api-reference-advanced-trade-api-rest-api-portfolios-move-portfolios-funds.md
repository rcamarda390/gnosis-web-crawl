---
title: "Move Portfolio Funds"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/portfolios/move-portfolios-funds
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Move Portfolio Funds."
relates_to:
---

# Move Portfolio Funds

> Source: https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/portfolios/move-portfolios-funds · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Move Portfolio Funds.

> Move funds between portfolios.

## OpenAPI

````yaml POST /api/v3/brokerage/portfolios/move_funds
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
/api/v3/brokerage/portfolios/move_funds:
post:
tags:
- Portfolios
summary: Move Portfolio Funds
description: Move funds between portfolios.
operationId: RetailBrokerageApi_MovePortfolioFunds
requestBody:
content:
application/json:
schema:
$ref: >-
#/components/schemas/coinbase.public_api.authed.retail_brokerage_api.MovePortfolioFundsRequest
required: true
responses:
'200':
description: A successful response.
content:
application/json:
schema:
$ref: >-
#/components/schemas/coinbase.public_api.authed.retail_brokerage_api.MovePortfolioFundsResponse
text/event-stream:
schema:
$ref: >-
#/components/schemas/coinbase.public_api.authed.retail_brokerage_api.MovePortfolioFundsResponse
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
- transfer
- OAuth2:
- wallet:transactions:transfer
components:
schemas:
coinbase.public_api.authed.retail_brokerage_api.MovePortfolioFundsRequest:
type: object
properties:
funds:
description: The amount to be moved to the specified portfolio.
allOf:
- $ref: '#/components/schemas/coinbase.portfolio_service.Amount'
source_portfolio_uuid:
type: string
example: 8bfc20d7-f7c6-4422-bf07-8243ca4169fe
description: The UUID of the portfolio to send funds from.
target_portfolio_uuid:
type: string
example: 8bfc20d7-f7c6-4422-bf07-8243ca4169fe
description: The UUID of the portfolio to send funds to.
coinbase.public_api.authed.retail_brokerage_api.MovePortfolioFundsResponse:
type: object
properties:
source_portfolio_uuid:
type: string
example: 8bfc20d7-f7c6-4422-bf07-8243ca4169fe
description: The UUID of the portfolio to send funds from.
target_portfolio_uuid:
type: string
example: 8bfc20d7-f7c6-4422-bf07-8243ca4169fe
description: The UUID of the portfolio to send funds to.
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
coinbase.portfolio_service.Amount:
type: object
properties:
value:
type: string
description: The amount of specified currency.
currency:
type: string
description: The currency symbol (e.g. USD).
description: Represents a monetary amount.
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
