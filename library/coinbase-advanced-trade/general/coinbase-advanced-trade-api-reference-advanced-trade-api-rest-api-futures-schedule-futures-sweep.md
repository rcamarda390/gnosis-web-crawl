---
title: "Schedule US Derivatives Sweep"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/futures/schedule-futures-sweep
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Schedule US Derivatives Sweep."
relates_to:
---

# Schedule US Derivatives Sweep

> Source: https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/futures/schedule-futures-sweep · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Schedule US Derivatives Sweep.

> Schedules a sweep of funds from FCM wallet to USD Spot wallet

## OpenAPI

````yaml POST /api/v3/brokerage/cfm/sweeps/schedule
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
/api/v3/brokerage/cfm/sweeps/schedule:
post:
tags:
- Futures
summary: Schedule Futures Sweep
description: Schedules a sweep of funds from FCM wallet to USD Spot wallet
operationId: RetailBrokerageApi_ScheduleFCMSweep
requestBody:
content:
application/json:
schema:
$ref: >-
#/components/schemas/coinbase.retail.rest.proxy.fcm.ScheduleFCMSweepRequest
required: true
responses:
'200':
description: A successful response.
content:
application/json:
schema:
$ref: >-
#/components/schemas/coinbase.retail.rest.proxy.fcm.ScheduleFCMSweepResponse
text/event-stream:
schema:
$ref: >-
#/components/schemas/coinbase.retail.rest.proxy.fcm.ScheduleFCMSweepResponse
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
coinbase.retail.rest.proxy.fcm.ScheduleFCMSweepRequest:
type: object
properties:
usd_amount:
type: string
description: >-
The amount of USD to be swept. By default, sweeps all available
excess funds.
title: ''
coinbase.retail.rest.proxy.fcm.ScheduleFCMSweepResponse:
type: object
properties:
success:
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
