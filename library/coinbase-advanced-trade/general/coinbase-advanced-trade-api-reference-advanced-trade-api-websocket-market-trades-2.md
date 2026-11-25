---
title: "Market trades: AsyncAPI"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/websocket/market-trades
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Market trades: AsyncAPI."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-websocket-market-trades.md
---

# Market trades

> Source: https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/websocket/market-trades · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Market trades: AsyncAPI.

## AsyncAPI

````yaml api-reference/advanced-trade-api/advanced-trade-asyncapi.json market_trades
id: market_trades
title: Market trades
description: |
Real-time trades for the subscribed products. Updates are collected over
the last 250 ms and sent together, so an update may contain one or many
trades.
servers:
- id: production
protocol: wss
host: advanced-trade-ws.coinbase.com
bindings: []
variables: []
address: market_trades
parameters: []
bindings: []
operations:
- &ref_1
id: marketTradesSubscribe
title: Subscribe to market trades
description: >-
Client sends a subscribe or unsubscribe request for the market_trades
channel.
type: receive
messages:
- &ref_3
id: subscribe_request
contentType: application/json
payload:
- name: Subscription request
description: Subscribe or unsubscribe to the market_trades channel.
type: object
properties:
- name: type
type: string
enumValues:
- subscribe
- unsubscribe
required: true
- name: channel
type: string
required: true
- name: product_ids
type: array
description: Products to subscribe to, for example BTC-USD.
required: true
properties:
- name: item
type: string
required: false
- name: jwt
type: string
description: >-
CDP JWT. Optional here; recommended for connection
reliability.
required: false
headers: []
jsonPayloadSchema:
type: object
additionalProperties: false
required:
- type
- channel
- product_ids
properties:
type:
type: string
enum:
- subscribe
- unsubscribe
default: subscribe
x-parser-schema-id:
channel:
type: string
default: market_trades
x-parser-schema-id:
product_ids:
type: array
items:
type: string
x-parser-schema-id:
description: Products to subscribe to, for example BTC-USD.
x-parser-schema-id:
jwt:
type: string
description: CDP JWT. Optional here; recommended for connection reliability.
x-parser-schema-id:
x-parser-schema-id:
title: Subscription request
description: Subscribe or unsubscribe to the market_trades channel.
example: |-
{
"type": "subscribe",
"channel": "market_trades",
"product_ids": [
"BTC-USD"
]
}
bindings: []
extensions:
- id: x-parser-unique-object-id
value: subscribe_request
bindings: []
extensions: &ref_0
- id: x-parser-unique-object-id
value: market_trades
- &ref_2
id: marketTradesStream
title: Market trades stream
description: Server streams market trades to subscribed clients.
type: send
messages:
- &ref_4
id: market_trades
contentType: application/json
payload:
- name: Market trades message
type: object
properties:
- name: channel
type: string
description: The channel that produced this message.
required: false
- name: timestamp
type: string
description: Server time the message was sent (RFC 3339).
required: false
- name: sequence_num
type: integer
description: >-
Per-connection message sequence number; use it to detect
dropped or out-of-order messages.
required: false
- name: events
type: array
required: false
properties:
- name: type
type: string
enumValues:
- snapshot
- update
required: false
- name: trades
type: array
required: false
properties:
- name: trade_id
type: string
description: Unique identifier of the trade.
required: false
- name: product_id
type: string
description: Product the trade occurred on.
required: false
- name: price
type: string
description: Price the trade executed at.
required: false
- name: size
type: string
description: Base size of the trade.
required: false
- name: side
type: string
description: The maker's side of the trade.
enumValues:
- BUY
- SELL
required: false
- name: time
type: string
description: Time the trade occurred (RFC 3339).
required: false
headers: []
jsonPayloadSchema:
type: object
properties:
channel:
type: string
description: The channel that produced this message.
const: market_trades
x-parser-schema-id:
timestamp:
type: string
format: date-time
description: Server time the message was sent (RFC 3339).
x-parser-schema-id:
sequence_num:
type: integer
description: >-
Per-connection message sequence number; use it to detect dropped
or out-of-order messages.
x-parser-schema-id:
events:
type: array
items:
type: object
properties:
type:
type: string
enum:
- snapshot
- update
x-parser-schema-id:
trades:
type: array
items:
type: object
properties:
trade_id:
type: string
description: Unique identifier of the trade.
x-parser-schema-id:
product_id:
type: string
description: Product the trade occurred on.
x-parser-schema-id:
price:
type: string
description: Price the trade executed at.
x-parser-schema-id:
size:
type: string
description: Base size of the trade.
x-parser-schema-id:
side:
type: string
enum:
- BUY
- SELL
description: The maker's side of the trade.
x-parser-schema-id:
time:
type: string
format: date-time
description: Time the trade occurred (RFC 3339).
x-parser-schema-id:
x-parser-schema-id: MarketTrade
x-parser-schema-id:
x-parser-schema-id:
x-parser-schema-id:
x-parser-schema-id: MarketTradesEnvelope
title: Market trades message
example: No examples found
bindings: []
extensions:
- id: x-parser-unique-object-id
value: market_trades
bindings: []
extensions: \*ref_0
sendOperations:
- \*ref_1
receiveOperations:
- \*ref_2
sendMessages:
- \*ref_3
receiveMessages:
- \*ref_4
extensions:
- id: x-parser-unique-object-id
value: market_trades
securitySchemes: []
````
