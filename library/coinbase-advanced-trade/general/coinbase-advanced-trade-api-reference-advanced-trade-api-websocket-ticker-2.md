---
title: "Ticker: AsyncAPI"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/websocket/ticker
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Ticker: AsyncAPI."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-websocket-ticker.md
---

# Ticker

> Source: https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/websocket/ticker · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Ticker: AsyncAPI.

## AsyncAPI

````yaml api-reference/advanced-trade-api/advanced-trade-asyncapi.json ticker
id: ticker
title: Ticker
description: |
Real-time price updates every time a match happens. Batches updates during
cascading matches to reduce bandwidth.
servers:
- id: production
protocol: wss
host: advanced-trade-ws.coinbase.com
bindings: []
variables: []
address: ticker
parameters: []
bindings: []
operations:
- &ref_1
id: tickerSubscribe
title: Subscribe to ticker
description: Client sends a subscribe or unsubscribe request for the ticker channel.
type: receive
messages:
- &ref_3
id: subscribe_request
contentType: application/json
payload:
- name: Subscription request
description: Subscribe or unsubscribe to the ticker channel.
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
default: ticker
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
description: Subscribe or unsubscribe to the ticker channel.
example: |-
{
"type": "subscribe",
"channel": "ticker",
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
value: ticker
- &ref_2
id: tickerStream
title: Ticker stream
description: Server streams ticker updates to subscribed clients.
type: send
messages:
- &ref_4
id: ticker
contentType: application/json
payload:
- name: Ticker message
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
- name: tickers
type: array
required: false
properties:
- name: type
type: string
required: false
- name: product_id
type: string
required: false
- name: price
type: string
description: Current price of the product.
required: false
- name: volume_24_h
type: string
description: 24-hour traded volume in base units.
required: false
- name: low_24_h
type: string
required: false
- name: high_24_h
type: string
required: false
- name: low_52_w
type: string
required: false
- name: high_52_w
type: string
required: false
- name: price_percent_chg_24_h
type: string
required: false
- name: best_bid
type: string
required: false
- name: best_ask
type: string
required: false
- name: best_bid_quantity
type: string
required: false
- name: best_ask_quantity
type: string
required: false
headers: []
jsonPayloadSchema:
type: object
properties:
channel:
type: string
description: The channel that produced this message.
const: ticker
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
tickers:
type: array
items:
type: object
properties:
type:
type: string
x-parser-schema-id:
product_id:
type: string
x-parser-schema-id:
price:
type: string
description: Current price of the product.
x-parser-schema-id:
volume_24_h:
type: string
description: 24-hour traded volume in base units.
x-parser-schema-id:
low_24_h:
type: string
x-parser-schema-id:
high_24_h:
type: string
x-parser-schema-id:
low_52_w:
type: string
x-parser-schema-id:
high_52_w:
type: string
x-parser-schema-id:
price_percent_chg_24_h:
type: string
x-parser-schema-id:
best_bid:
type: string
x-parser-schema-id:
best_ask:
type: string
x-parser-schema-id:
best_bid_quantity:
type: string
x-parser-schema-id:
best_ask_quantity:
type: string
x-parser-schema-id:
x-parser-schema-id: Ticker
x-parser-schema-id:
x-parser-schema-id:
x-parser-schema-id:
x-parser-schema-id: TickerEnvelope
title: Ticker message
example: No examples found
bindings: []
extensions:
- id: x-parser-unique-object-id
value: ticker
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
value: ticker
securitySchemes: []
````
