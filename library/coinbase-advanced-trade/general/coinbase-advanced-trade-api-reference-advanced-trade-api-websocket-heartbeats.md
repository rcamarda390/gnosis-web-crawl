---
title: "Heartbeats"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/websocket/heartbeats
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Heartbeats."
relates_to:
---

# Heartbeats

> Source: https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/websocket/heartbeats · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Heartbeats.

> Real-time server pings (every second) to keep all connections open. Each
message carries a heartbeat_counter so clients can detect missed messages.
No products or authentication required.

## AsyncAPI

````yaml api-reference/advanced-trade-api/advanced-trade-asyncapi.json heartbeats
id: heartbeats
title: Heartbeats
description: |
Real-time server pings (every second) to keep all connections open. Each
message carries a heartbeat_counter so clients can detect missed messages.
No products or authentication required.
servers:
- id: production
protocol: wss
host: advanced-trade-ws.coinbase.com
bindings: []
variables: []
address: heartbeats
parameters: []
bindings: []
operations:
- &ref_1
id: heartbeatsSubscribe
title: Subscribe to heartbeats
description: >-
Client sends a subscribe or unsubscribe request for the heartbeats
channel.
type: receive
messages:
- &ref_3
id: subscribe_request
contentType: application/json
payload:
- name: Subscription request
description: Subscribe or unsubscribe to the heartbeats channel.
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
- name: jwt
type: string
description: CDP JWT. Optional; recommended for connection reliability.
required: false
headers: []
jsonPayloadSchema:
type: object
additionalProperties: false
required:
- type
- channel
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
default: heartbeats
x-parser-schema-id:
jwt:
type: string
description: CDP JWT. Optional; recommended for connection reliability.
x-parser-schema-id:
x-parser-schema-id:
title: Subscription request
description: Subscribe or unsubscribe to the heartbeats channel.
example: |-
{
"type": "subscribe",
"channel": "heartbeats"
}
bindings: []
extensions:
- id: x-parser-unique-object-id
value: subscribe_request
bindings: []
extensions: &ref_0
- id: x-parser-unique-object-id
value: heartbeats
- &ref_2
id: heartbeatsStream
title: Heartbeat stream
description: Server streams heartbeat messages to subscribed clients.
type: send
messages:
- &ref_4
id: heartbeat
contentType: application/json
payload:
- name: Heartbeat message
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
- name: current_time
type: string
required: false
- name: heartbeat_counter
type: integer
description: >-
Increments each heartbeat; verifies no messages were
missed.
required: false
headers: []
jsonPayloadSchema:
type: object
properties:
channel:
type: string
description: The channel that produced this message.
const: heartbeats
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
current_time:
type: string
x-parser-schema-id:
heartbeat_counter:
type: integer
description: >-
Increments each heartbeat; verifies no messages were
missed.
x-parser-schema-id:
x-parser-schema-id:
x-parser-schema-id:
x-parser-schema-id: HeartbeatEnvelope
title: Heartbeat message
example: |-
{
"channel": "",
"timestamp": "",
"sequence_num": 123,
"events": {
"current_time": "",
"heartbeat_counter": 123
}
}
bindings: []
extensions:
- id: x-parser-unique-object-id
value: heartbeat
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
value: heartbeats
securitySchemes: []
````
