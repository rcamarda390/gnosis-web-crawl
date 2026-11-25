---
title: "Cancel Pending US Derivatives Sweep"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/futures/cancel-pending-futures-sweep
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Cancel Pending US Derivatives Sweep."
relates_to:
---

# Cancel Pending US Derivatives Sweep

> Source: https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/futures/cancel-pending-futures-sweep · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Cancel Pending US Derivatives Sweep.

> Cancel the pending sweep of funds from FCM wallet to USD Spot wallet

## OpenAPI

````yaml DELETE /api/v3/brokerage/cfm/sweeps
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
/api/v3/brokerage/cfm/sweeps:
delete:
tags:
- Futures
summary: Cancel Pending Futures Sweep
description: Cancel the pending sweep of funds from FCM wallet to USD Spot wallet
operationId: RetailBrokerageApi_CancelFCMSweep
responses:
'200':
description: A successful response.
content:
application/json:
schema:
$ref: >-
#/components/schemas/coinbase.retail.rest.proxy.fcm.CancelFCMSweepResponse
text/event-stream:
schema:
$ref: >-
#/components/schemas/coinbase.retail.rest.proxy.fcm.CancelFCMSweepResponse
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
coinbase.retail.rest.proxy.fcm.CancelFCMSweepResponse:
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
