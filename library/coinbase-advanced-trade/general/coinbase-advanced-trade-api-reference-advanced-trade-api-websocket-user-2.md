---
title: "User orders and positions: AsyncAPI"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/websocket/user
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use User orders and positions: AsyncAPI."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-websocket-user.md
---

# User orders and positions

> Source: https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/websocket/user · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use User orders and positions: AsyncAPI.

## AsyncAPI

````yaml api-reference/advanced-trade-api/advanced-trade-asyncapi.json user
id: user
title: User orders and positions
description: |
Authenticated. Sends updates on a user's open orders and current
positions, including all subsequent updates. This is the only channel that
accepts `-USDC` product IDs.
One connection per user. `product_ids` is optional; omit it for all products.
To add products, unsubscribe and open a new connection with the expanded list.
Open orders arrive in the snapshot batched by 50. The first message with fewer
than 50 orders is the last of that snapshot.
servers:
- id: production
protocol: wss
host: advanced-trade-ws.coinbase.com
bindings: []
variables: []
address: user
parameters: []
bindings: []
operations:
- &ref_1
id: userSubscribe
title: Subscribe to user updates
description: >-
Client sends an authenticated subscribe or unsubscribe request for the
user channel. A JWT is required.
type: receive
messages:
- &ref_3
id: subscribe_request
contentType: application/json
payload:
- name: Subscription request
description: Subscribe to the user channel. A JWT is required to receive data.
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
description: >-
Products to include. Omit to receive all products. To add
products later, unsubscribe and open a new connection with the
expanded list.
required: false
properties:
- name: item
type: string
required: false
- name: jwt
type: string
description: CDP JWT. Required to receive data on this channel.
required: true
headers: []
jsonPayloadSchema:
type: object
additionalProperties: false
required:
- type
- channel
- jwt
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
default: user
x-parser-schema-id:
product_ids:
type: array
items:
type: string
x-parser-schema-id:
description: >-
Products to include. Omit to receive all products. To add
products later, unsubscribe and open a new connection with the
expanded list.
x-parser-schema-id:
jwt:
type: string
description: CDP JWT. Required to receive data on this channel.
x-parser-schema-id:
x-parser-schema-id:
title: Subscription request
description: Subscribe to the user channel. A JWT is required to receive data.
example: |-
{
"type": "subscribe",
"channel": "user",
"product_ids": [
"BTC-USD"
],
"jwt": ""
}
bindings: []
extensions:
- id: x-parser-unique-object-id
value: subscribe_request
bindings: []
extensions: &ref_0
- id: x-parser-unique-object-id
value: user
- &ref_2
id: userStream
title: User stream
description: >-
Server streams the user's order and position updates to the subscribed
client.
type: send
messages:
- &ref_4
id: user
contentType: application/json
payload:
- name: User message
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
- name: orders
type: array
required: false
properties:
- name: avg_price
type: string
description: Average filled price of the order so far.
required: false
- name: cancel_reason
type: string
description: Reason for order cancellation.
required: false
- name: client_order_id
type: string
description: >-
Unique identifier of the order specified by the
client.
required: false
- name: completion_percentage
type: string
description: Percentage of order completion.
required: false
- name: contract_expiry_type
type: string
description: Contract expiry type for the order.
enumValues:
- UNKNOWN_CONTRACT_EXPIRY
- EXPIRING
- PERPETUAL
required: false
- name: cumulative_quantity
type: string
description: Amount the order is filled, in base currency.
required: false
- name: filled_value
type: string
description: Value of the filled order.
required: false
- name: leaves_quantity
type: string
description: >-
Amount remaining, in the same currency the order was
placed in (quote or base).
required: false
- name: limit_price
type: string
description: >-
Limit price when the order is a Limit or Stop Limit
type; "0" otherwise.
required: false
- name: number_of_fills
type: string
description: Number of fills for the order.
required: false
- name: order_id
type: string
description: Unique identifier of the order.
required: false
- name: order_side
type: string
description: Side of the order.
enumValues:
- BUY
- SELL
required: false
- name: order_type
type: string
description: Type of the order.
enumValues:
- LIMIT
- MARKET
- STOP_LIMIT
required: false
- name: outstanding_hold_amount
type: string
description: Outstanding hold amount for the order.
required: false
- name: post_only
type: string
description: Whether the order is post-only.
enumValues:
- 'true'
- 'false'
required: false
- name: product_id
type: string
description: The product this order was placed on.
required: false
- name: product_type
type: string
description: Product type of the order.
enumValues:
- UNKNOWN_PRODUCT_TYPE
- SPOT
- FUTURE
required: false
- name: reject_reason
type: string
description: Reason for order rejection.
required: false
- name: retail_portfolio_id
type: string
description: The ID of the portfolio this order is associated with.
required: false
- name: risk_managed_by
type: string
description: Who manages the risk for this order.
enumValues:
- UNKNOWN_RISK_MANAGEMENT_TYPE
- MANAGED_BY_FCM
- MANAGED_BY_VENUE
required: false
- name: status
type: string
description: >-
Current order state. PENDING is not yet open; OPEN is
waiting to fill; FILLED is 100% filled; CANCEL_QUEUED
is queued for cancellation by the user or the system;
CANCELLED has been cancelled; EXPIRED means a TWAP was
not filled by its expiry; FAILED means the order could
not be placed.
enumValues:
- PENDING
- OPEN
- FILLED
- CANCEL_QUEUED
- CANCELLED
- EXPIRED
- FAILED
required: false
- name: stop_price
type: string
description: >-
Stop price when the order is a Stop Limit type; "0"
otherwise.
required: false
- name: time_in_force
type: string
description: Time in force of the order.
enumValues:
- UNKNOWN_TIME_IN_FORCE
- GOOD_UNTIL_DATE_TIME
- GOOD_UNTIL_CANCELLED
- IMMEDIATE_OR_CANCEL
- FILL_OR_KILL
required: false
- name: total_fees
type: string
description: Commission paid for the order.
required: false
- name: total_value_after_fees
type: string
description: Total value of the order after fees.
required: false
- name: trigger_status
type: string
description: Trigger status for stop orders.
enumValues:
- UNKNOWN_TRIGGER_STATUS
- INVALID_ORDER_TYPE
- STOP_PENDING
- STOP_TRIGGERED
required: false
- name: creation_time
type: string
description: When the order was placed.
required: false
- name: end_time
type: string
description: >-
Order end time, or 0001-01-01T00:00:00Z when not
applicable.
required: false
- name: start_time
type: string
description: >-
Order start time, or 0001-01-01T00:00:00Z when not
applicable.
required: false
- name: positions
type: object
description: >-
Futures and prediction-market positions for the user.
Numeric values are in USDC. This object is beta and empty
by default; enable it through CDP Discord
(https://discord.com/invite/cdp).
required: false
properties:
- name: perpetual_futures_positions
type: array
required: false
properties:
- name: product_id
type: string
description: Instrument the position is in, e.g. BTC-PERP-INTX.
required: false
- name: portfolio_uuid
type: string
description: >-
The uuid of the portfolio this position is
associated with.
required: false
- name: vwap
type: string
description: >-
Price of the position based on the last settlement
period.
required: false
- name: entry_vwap
type: string
description: >-
Volume-weighted entry price of the position (not
reset to the last funding price).
required: false
- name: position_side
type: string
description: Side of the position.
enumValues:
- Long
- Short
required: false
- name: margin_type
type: string
description: Margin type of the position.
enumValues:
- Cross
- Isolated
required: false
- name: net_size
type: string
description: >-
Size of the position; positive is long, negative
is short.
required: false
- name: buy_order_size
type: string
description: Cumulative size of all open buy orders.
required: false
- name: sell_order_size
type: string
description: Cumulative size of all open sell orders.
required: false
- name: leverage
type: string
description: Leverage of the position.
required: false
- name: mark_price
type: string
description: >-
Current mark price for the instrument, used in
risk and margin calculations.
required: false
- name: liquidation_price
type: string
description: Price at which the position will be liquidated.
required: false
- name: im_notional
type: string
description: >-
Amount this position contributes to the initial
margin.
required: false
- name: mm_notional
type: string
description: >-
Amount this position contributes to the
maintenance margin.
required: false
- name: position_notional
type: string
description: Notional value of the position.
required: false
- name: unrealized_pnl
type: string
description: >-
Profit or loss of this position (resets to 0 after
settlement).
required: false
- name: aggregated_pnl
type: string
description: >-
Total profit or loss of this position since it was
opened.
required: false
- name: expiring_futures_positions
type: array
required: false
properties:
- name: product_id
type: string
description: >-
Instrument the position is in, e.g.
BTC-12Jun24-CDE.
required: false
- name: side
type: string
description: Side of the position.
enumValues:
- Long
- Short
required: false
- name: number_of_contracts
type: string
description: Size of the position in contracts.
required: false
- name: realized_pnl
type: string
description: Realized PnL for the position.
required: false
- name: unrealized_pnl
type: string
description: Current unrealized PnL for the position.
required: false
- name: entry_price
type: string
description: Average entry price of the position.
required: false
- name: prediction_market_positions
type: array
description: >-
Prediction-market positions. Beta; currently returned
as an empty array.
required: false
properties:
- name: item
type: object
required: false
headers: []
jsonPayloadSchema:
type: object
properties:
channel:
type: string
description: The channel that produced this message.
const: user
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
orders:
type: array
items:
type: object
properties:
avg_price:
type: string
description: Average filled price of the order so far.
x-parser-schema-id:
cancel_reason:
type: string
description: Reason for order cancellation.
x-parser-schema-id:
client_order_id:
type: string
description: >-
Unique identifier of the order specified by the
client.
x-parser-schema-id:
completion_percentage:
type: string
description: Percentage of order completion.
x-parser-schema-id:
contract_expiry_type:
type: string
enum:
- UNKNOWN_CONTRACT_EXPIRY
- EXPIRING
- PERPETUAL
description: Contract expiry type for the order.
x-parser-schema-id:
cumulative_quantity:
type: string
description: Amount the order is filled, in base currency.
x-parser-schema-id:
filled_value:
type: string
description: Value of the filled order.
x-parser-schema-id:
leaves_quantity:
type: string
description: >-
Amount remaining, in the same currency the order was
placed in (quote or base).
x-parser-schema-id:
limit_price:
type: string
description: >-
Limit price when the order is a Limit or Stop Limit
type; "0" otherwise.
x-parser-schema-id:
number_of_fills:
type: string
description: Number of fills for the order.
x-parser-schema-id:
order_id:
type: string
description: Unique identifier of the order.
x-parser-schema-id:
order_side:
type: string
enum:
- BUY
- SELL
description: Side of the order.
x-parser-schema-id:
order_type:
type: string
enum:
- LIMIT
- MARKET
- STOP_LIMIT
description: Type of the order.
x-parser-schema-id:
outstanding_hold_amount:
type: string
description: Outstanding hold amount for the order.
x-parser-schema-id:
post_only:
type: string
enum:
- 'true'
- 'false'
description: Whether the order is post-only.
x-parser-schema-id:
product_id:
type: string
description: The product this order was placed on.
x-parser-schema-id:
product_type:
type: string
enum:
- UNKNOWN_PRODUCT_TYPE
- SPOT
- FUTURE
description: Product type of the order.
x-parser-schema-id:
reject_reason:
type: string
description: Reason for order rejection.
x-parser-schema-id:
retail_portfolio_id:
type: string
description: >-
The ID of the portfolio this order is associated
with.
x-parser-schema-id:
risk_managed_by:
type: string
enum:
- UNKNOWN_RISK_MANAGEMENT_TYPE
- MANAGED_BY_FCM
- MANAGED_BY_VENUE
description: Who manages the risk for this order.
x-parser-schema-id:
status:
type: string
enum:
- PENDING
- OPEN
- FILLED
- CANCEL_QUEUED
- CANCELLED
- EXPIRED
- FAILED
description: >-
Current order state. PENDING is not yet open; OPEN
is waiting to fill; FILLED is 100% filled;
CANCEL_QUEUED is queued for cancellation by the user
or the system; CANCELLED has been cancelled; EXPIRED
means a TWAP was not filled by its expiry; FAILED
means the order could not be placed.
x-parser-schema-id:
stop_price:
type: string
description: >-
Stop price when the order is a Stop Limit type; "0"
otherwise.
x-parser-schema-id:
time_in_force:
type: string
enum:
- UNKNOWN_TIME_IN_FORCE
- GOOD_UNTIL_DATE_TIME
- GOOD_UNTIL_CANCELLED
- IMMEDIATE_OR_CANCEL
- FILL_OR_KILL
description: Time in force of the order.
x-parser-schema-id:
total_fees:
type: string
description: Commission paid for the order.
x-parser-schema-id:
total_value_after_fees:
type: string
description: Total value of the order after fees.
x-parser-schema-id:
trigger_status:
type: string
enum:
- UNKNOWN_TRIGGER_STATUS
- INVALID_ORDER_TYPE
- STOP_PENDING
- STOP_TRIGGERED
description: Trigger status for stop orders.
x-parser-schema-id:
creation_time:
type: string
format: date-time
description: When the order was placed.
x-parser-schema-id:
end_time:
type: string
format: date-time
description: >-
Order end time, or 0001-01-01T00:00:00Z when not
applicable.
x-parser-schema-id:
start_time:
type: string
format: date-time
description: >-
Order start time, or 0001-01-01T00:00:00Z when not
applicable.
x-parser-schema-id:
x-parser-schema-id: Order
x-parser-schema-id:
positions:
type: object
description: >-
Futures and prediction-market positions for the user.
Numeric values are in USDC. This object is beta and empty
by default; enable it through CDP Discord
(https://discord.com/invite/cdp).
properties:
perpetual_futures_positions:
type: array
items:
type: object
properties:
product_id:
type: string
description: >-
Instrument the position is in, e.g.
BTC-PERP-INTX.
x-parser-schema-id:
portfolio_uuid:
type: string
description: >-
The uuid of the portfolio this position is
associated with.
x-parser-schema-id:
vwap:
type: string
description: >-
Price of the position based on the last
settlement period.
x-parser-schema-id:
entry_vwap:
type: string
description: >-
Volume-weighted entry price of the position (not
reset to the last funding price).
x-parser-schema-id:
position_side:
type: string
enum:
- Long
- Short
description: Side of the position.
x-parser-schema-id:
margin_type:
type: string
enum:
- Cross
- Isolated
description: Margin type of the position.
x-parser-schema-id:
net_size:
type: string
description: >-
Size of the position; positive is long, negative
is short.
x-parser-schema-id:
buy_order_size:
type: string
description: Cumulative size of all open buy orders.
x-parser-schema-id:
sell_order_size:
type: string
description: Cumulative size of all open sell orders.
x-parser-schema-id:
leverage:
type: string
description: Leverage of the position.
x-parser-schema-id:
mark_price:
type: string
description: >-
Current mark price for the instrument, used in
risk and margin calculations.
x-parser-schema-id:
liquidation_price:
type: string
description: Price at which the position will be liquidated.
x-parser-schema-id:
im_notional:
type: string
description: >-
Amount this position contributes to the initial
margin.
x-parser-schema-id:
mm_notional:
type: string
description: >-
Amount this position contributes to the
maintenance margin.
x-parser-schema-id:
position_notional:
type: string
description: Notional value of the position.
x-parser-schema-id:
unrealized_pnl:
type: string
description: >-
Profit or loss of this position (resets to 0
after settlement).
x-parser-schema-id:
aggregated_pnl:
type: string
description: >-
Total profit or loss of this position since it
was opened.
x-parser-schema-id:
x-parser-schema-id: PerpetualFuturesPosition
x-parser-schema-id:
expiring_futures_positions:
type: array
items:
type: object
properties:
product_id:
type: string
description: >-
Instrument the position is in, e.g.
BTC-12Jun24-CDE.
x-parser-schema-id:
side:
type: string
enum:
- Long
- Short
description: Side of the position.
x-parser-schema-id:
number_of_contracts:
type: string
description: Size of the position in contracts.
x-parser-schema-id:
realized_pnl:
type: string
description: Realized PnL for the position.
x-parser-schema-id:
unrealized_pnl:
type: string
description: Current unrealized PnL for the position.
x-parser-schema-id:
entry_price:
type: string
description: Average entry price of the position.
x-parser-schema-id:
x-parser-schema-id: ExpiringFuturesPosition
x-parser-schema-id:
prediction_market_positions:
type: array
description: >-
Prediction-market positions. Beta; currently returned
as an empty array.
items:
type: object
x-parser-schema-id:
x-parser-schema-id:
x-parser-schema-id: Positions
x-parser-schema-id:
x-parser-schema-id:
x-parser-schema-id: UserEnvelope
title: User message
example: No examples found
bindings: []
extensions:
- id: x-parser-unique-object-id
value: user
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
value: user
securitySchemes: []
````
