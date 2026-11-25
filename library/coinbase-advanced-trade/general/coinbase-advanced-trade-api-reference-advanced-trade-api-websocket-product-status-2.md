---
title: "Product status: AsyncAPI"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/websocket/product-status
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Product status: AsyncAPI."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-websocket-product-status.md
---

# Product status

> Source: https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/websocket/product-status · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Product status: AsyncAPI.

## AsyncAPI

````yaml api-reference/advanced-trade-api/advanced-trade-asyncapi.json status
id: status
title: Product status
description: |
Sends all products and currencies on a preset interval. Provide the
product_ids you want status for.
servers:
- id: production
protocol: wss
host: advanced-trade-ws.coinbase.com
bindings: []
variables: []
address: status
parameters: []
bindings: []
operations:
- &ref_1
id: statusSubscribe
title: Subscribe to status
description: Client sends a subscribe or unsubscribe request for the status channel.
type: receive
messages:
- &ref_3
id: subscribe_request
contentType: application/json
payload:
- name: Subscription request
description: Subscribe or unsubscribe to the status channel.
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
default: status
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
description: Subscribe or unsubscribe to the status channel.
example: |-
{
"type": "subscribe",
"channel": "status",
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
value: status
- &ref_2
id: statusStream
title: Status stream
description: Server streams product status updates to subscribed clients.
type: send
messages:
- &ref_4
id: status
contentType: application/json
payload:
- name: Status message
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
- name: products
type: array
required: false
properties:
- name: product_type
type: string
required: false
- name: id
type: string
required: false
- name: base_currency
type: string
required: false
- name: quote_currency
type: string
required: false
- name: base_increment
type: string
required: false
- name: quote_increment
type: string
required: false
- name: display_name
type: string
required: false
- name: status
type: string
description: Trading status, e.g. online.
required: false
- name: status_message
type: string
required: false
- name: min_market_funds
type: string
required: false
headers: []
jsonPayloadSchema:
type: object
properties:
channel:
type: string
description: The channel that produced this message.
const: status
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
products:
type: array
items:
type: object
properties:
product_type:
type: string
x-parser-schema-id:
id:
type: string
x-parser-schema-id:
base_currency:
type: string
x-parser-schema-id:
quote_currency:
type: string
x-parser-schema-id:
base_increment:
type: string
x-parser-schema-id:
quote_increment:
type: string
x-parser-schema-id:
display_name:
type: string
x-parser-schema-id:
status:
type: string
description: Trading status, e.g. online.
x-parser-schema-id:
status_message:
type: string
x-parser-schema-id:
min_market_funds:
type: string
x-parser-schema-id:
x-parser-schema-id: ProductStatus
x-parser-schema-id:
x-parser-schema-id:
x-parser-schema-id:
x-parser-schema-id: StatusEnvelope
title: Status message
example: No examples found
bindings: []
extensions:
- id: x-parser-unique-object-id
value: status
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
value: status
securitySchemes: []
````
