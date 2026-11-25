---
title: "Listen for Order Updates with the WebSocket SDK: Subscribing to the User Channel"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/sdk-websocket
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Listen for Order Updates with the WebSocket SDK: Subscribing to the User Channel."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-sdk-websocket.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-sdk-websocket-2.md
---

# Listen for Order Updates with the WebSocket SDK

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/sdk-websocket · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Listen for Order Updates with the WebSocket SDK: Subscribing to the User Channel.

## Subscribing to the User Channel

Now let's integrate the WebSocket SDK!
Let's call the [User](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-websocket-user.md) channel to receive updates on the order. This channel sends updates on all of a user's open orders.
First, let's define the on_message function. This function:
\* Checks for all messages from the user channel'
\* Checks if the message is an update on our order.
\* Sets the order_filled variable to True if the order is filled.
```python lines wrap theme={null}
def on_message(msg):
global order_filled
global limit_order_id
message_data = json.loads(msg)
if 'channel' in message_data and message_data['channel'] == 'user':
orders = message_data['events'][0]['orders']
for order in orders:
order_id = order['order_id']
if order_id == limit_order_id and order['status'] == 'FILLED':
order_filled = True
```
Now, let's subscribe to the user and heartbeats channels and run the client in a while loop to wait for the order to be filled before closing the connection.
```python lines wrap theme={null}
limit_order_id = ""
order_filled = False
ws_client = WSClient(api_key=api_key, api_secret=api_secret, on_message=on_message, verbose=True)
ws_client.open()
ws_client.subscribe(["BTC-USD"], ["heartbeats", "user"])
while not order_filled:
ws_client.sleep_with_exception_check(1)
print(f"order {limit_order_id} filled!")
ws_client.close()
```
Lastly, let's put it all together! We will integrate the REST SDK code from the [Placing a Limit-buy Order](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-sdk-rest-api.md) exercise with the WebSocket SDK code from the previous section.
> [!NOTE]
>
> Don’t forget to add your own custom client_order_id. For learning purposes, we’ve pre-filled it to an arbitrary string.
```python [expandable] lines wrap theme={null}
from coinbase.rest import RESTClient
from coinbase.websocket import WSClient
import json
import math
api_key = "organizations/{org_id}/apiKeys/{key_id}"
api_secret = "-----BEGIN EC PRIVATE KEY-----\nYOUR PRIVATE KEY\n-----END EC PRIVATE KEY-----\n"
limit_order_id = ""
order_filled = False
def on_message(msg):
global order_filled
global limit_order_id
message_data = json.loads(msg)
if 'channel' in message_data and message_data['channel'] == 'user':
orders = message_data['events'][0]['orders']
for order in orders:
order_id = order['order_id']
if order_id == limit_order_id and order['status'] == 'FILLED':
order_filled = True
# initialize REST and WebSocket clients
rest_client = RESTClient(api_key=api_key, api_secret=api_secret, verbose=True)
ws_client = WSClient(api_key=api_key, api_secret=api_secret, on_message=on_message, verbose=True)
# open WebSocket connection and subscribe to channels
ws_client.open()
ws_client.subscribe(["BTC-USD"], ["heartbeats", "user"])
# get current price of BTC-USD and place limit-buy order 5% below
product = rest_client.get_product("BTC-USD")
btc_usd_price = float(product["price"])
adjusted_btc_usd_price = str(math.floor(btc_usd_price - (btc_usd_price \* 0.05)))
limit_order = rest_client.limit_order_gtc_buy(
client_order_id="00000003",
product_id="BTC-USD",
base_size="0.0002",
limit_price=adjusted_btc_usd_price
)
limit_order_id = limit_order["order_id"]
# wait for order to fill
while not order_filled:
ws_client.sleep_with_exception_check(1)
print(f"order {limit_order_id} filled!")
ws_client.close()
```

## Subscribing to the User Channel (cont. 1)

And we are done!
You can now use the WebSocket SDK to subscribe to channels and receive real-time updates from the Coinbase Advanced API.
