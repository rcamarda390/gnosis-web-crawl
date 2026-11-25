---
title: "Advanced Trade WebSockets. Setup, Authentication, and Subscriptions: Example: Connecting Without Authentication (Market "
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/websocket
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Advanced Trade WebSockets. Setup, Authentication, and Subscriptions: Example: Connecting Without Authentication (Market ."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-websocket.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-websocket-3.md
---

# Advanced Trade WebSockets. Setup, Authentication, and Subscriptions

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/websocket · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Advanced Trade WebSockets. Setup, Authentication, and Subscriptions: Example: Connecting Without Authentication (Market .

## Example: Connecting Without Authentication (Market Data Endpoint)

For public data, you can set up a basic WebSocket connection without authentication. Here is an example in Python that connects to the market data WebSocket and subscribes to the ticker channel for the BTC-USD product.
First, let’s install the necessary dependency::
pip install websocket
```python [expandable] lines wrap theme={null}
import websocket
import json
# Market Data WebSocket URL
WS_URL = "wss://advanced-trade-ws.coinbase.com"
def on_open(ws):
# Subscribe to the ticker channel for BTC-USD
subscribe_message = {
"type": "subscribe",
"product_ids": ["BTC-USD"],
"channel": "ticker"
}
ws.send(json.dumps(subscribe_message))
print("Subscribed to BTC-USD ticker channel")
def on_message(ws, message):
data = json.loads(message)
print(f"Received message: {data}")
def on_error(ws, error):
print(f"Error: {error}")
def on_close(ws):
print("Connection closed")
# Create the WebSocket connection
ws = websocket.WebSocketApp(
WS_URL,
on_open=on_open,
on_message=on_message,
on_error=on_error,
on_close=on_close
)
ws.run_forever()
```
In this example, once the connection is established, the client sends a subscription message to the ticker channel for the BTC-USD product. The WebSocket then begins streaming real-time price updates for that product.

## Example: Connecting With Authentication (User Order Data Endpoint)

For user-specific data, such as order updates, you must authenticate using a JWT. Below is an example in Python that connects to the User Order Data WebSocket and subscribes to the user channel.
First, let’s install the necessary dependencies:
```python [expandable] lines wrap theme={null}
pip install websocket "pyjwt[crypto]"
import websocket
import json
import jwt # PyJWT library
import time
import uuid
# User Order Data WebSocket URL
WS_USER_URL = "wss://advanced-trade-ws-user.coinbase.com"
# Example JWT generation (Replace with your actual API_KEY and SIGNING_KEY)
API_KEY = "organizations/{org_id}/apiKeys/{key_id}"
SIGNING_KEY = "-----BEGIN EC PRIVATE KEY-----\nYOUR_PRIVATE_KEY_HERE\n-----END EC PRIVATE KEY-----\n"
def generate_jwt():
current_time = int(time.time())
payload = {
"iss": "cdp",
"nbf": current_time,
"exp": current_time + 120, # JWT valid for 120 seconds
"sub": API_KEY,
}
headers = {
"kid": API_KEY,
"nonce": uuid.uuid4().hex
}
return jwt.encode(payload, SIGNING_KEY, algorithm="ES256", headers=headers)
def on_open(ws):
# Generate JWT
token = generate_jwt()
# Subscribe to the user channel for BTC-USD orders
subscribe_message = {
"type": "subscribe",
"channel": "user",
"product_ids": ["BTC-USD"],
"jwt": token
}
ws.send(json.dumps(subscribe_message))
print("Subscribed to user channel for BTC-USD orders")
def on_message(ws, message):
data = json.loads(message)
print(f"Received message: {data}")
def on_error(ws, error):
print(f"Error: {error}")
def on_close(ws):
print("Connection closed")
# Create the WebSocket connection
ws = websocket.WebSocketApp(
WS_USER_URL,
on_open=on_open,
on_message=on_message,
on_error=on_error,
on_close=on_close
)
ws.run_forever()
```
In this authenticated example, we generate a JWT using the PyJWT library and include it in the subscription message for the user channel. This allows the client to receive real-time updates related to the user's orders for the BTC-USD product.

## 3. Authentication and Subscriptions

WebSocket connections that interact with user-specific data on the Coinbase Developer Platform's Advanced Trade product require authentication via JSON Web Tokens (JWTs). This section will guide developers through generating JWTs, subscribing to channels, and managing multiple subscriptions effectively.

## Generating and Using JWT Tokens

To subscribe to user-specific channels, such as the user or futures_balance_summary channels, you must include a valid JWT in the subscription message. The JWT is generated using your API key and signing key.

## Steps to Generate a JWT Token:

\* Obtain your API key and signing key from the Coinbase Developer Platform.
\* Use the JWT to authenticate when subscribing to user-related data channels.
\* JWT tokens expire after 2 minutes, so they must be refreshed regularly.
