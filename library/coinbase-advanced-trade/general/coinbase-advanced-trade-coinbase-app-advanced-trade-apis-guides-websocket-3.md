---
title: "Advanced Trade WebSockets. Setup, Authentication, and Subscriptions: Example: Generating a JWT in Python"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/websocket
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Advanced Trade WebSockets. Setup, Authentication, and Subscriptions: Example: Generating a JWT in Python."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-websocket.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-websocket-2.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-websocket-4.md
---

# Advanced Trade WebSockets. Setup, Authentication, and Subscriptions

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/websocket · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Advanced Trade WebSockets. Setup, Authentication, and Subscriptions: Example: Generating a JWT in Python.

## Example: Generating a JWT in Python

First, ensure you have the required dependencies installed:
pip install websocket-client PyJWT cryptography
Then, generate the JWT for authentication:
```python [expandable] lines wrap theme={null}
import jwt # PyJWT library
import time
import uuid
# Example API and Signing Keys (replace with actual values)
API_KEY = "organizations/{org_id}/apiKeys/{key_id}"
SIGNING_KEY = "-----BEGIN EC PRIVATE KEY-----\nYOUR_PRIVATE_KEY_HERE\n-----END EC PRIVATE KEY-----\n"
def generate_jwt():
current_time = int(time.time())
payload = {
"iss": "cdp",
"nbf": current_time,
"exp": current_time + 120, # valid for 120 seconds
"sub": API_KEY,
}
headers = {
"kid": API_KEY,
"nonce": uuid.uuid4().hex
}
token = jwt.encode(payload, SIGNING_KEY, algorithm="ES256", headers=headers)
return token
# Example JWT
token = generate_jwt()
print(f"Generated JWT: {token}")
```
This JWT must be included in all subscription messages for user-specific channels.

## Subscribing to Channels

To receive data from WebSocket channels, you need to send a subscription message after establishing the WebSocket connection. Each channel subscription must specify the product IDs (e.g., BTC-USD, ETH-USD) and, if required, a JWT for authentication.

## Example Subscription Message (Authenticated User Channel)

Here’s how to subscribe to the user channel for receiving updates on your orders:
```python lines wrap theme={null}
subscribe_message = {
"type": "subscribe",
"channel": "user",
"product_ids": ["BTC-USD"],
"jwt": generate_jwt()
}
```

## Example Subscription Message (Market Data Channel)

For public market data, no JWT is required:
```python lines wrap theme={null}
subscribe_message = {
"type": "subscribe",
"product_ids": ["BTC-USD", "ETH-USD"],
"channel": "ticker"
}
```

## Channel Overview

Coinbase Advanced Trade WebSockets provide access to multiple channels, each serving different purposes. Below is an overview of the available channels:
| Channel | Description | Authentication Required |
| :- | :- | :- |
| ticker | Real-time price updates every time a match happens | No |
| ticker\_batch | Real-time price updates every 5000 milliseconds | No |
| market\_trades | Real-time updates every time a market trade happens | No |
| status | Sends all products and currencies on a preset interval | No |
| level2 | All updates and easiest way to keep order book snapshot | No |
| candles | Price updates aggregated into time intervals | No |
| user | Only sends messages that include the authenticated user | Yes |
| heartbeats | Real-time server pings to keep all connections open | No |
| futures\_balance\_summary | Real-time updates every time a user's futures balance changes | Yes |
Each subscription can handle only one channel at a time, so if you want to receive data from multiple channels, send a separate subscription message for each.

## Best Practices for Subscriptions

1. \*\*Load Balancing Across WebSocket Connections\*\*
When subscribing to multiple channels or products, it is recommended to spread the load across different WebSocket connections. For example, instead of subscribing to multiple high-volume products (like BTC-USD and ETH-USD) on the same connection, open separate WebSocket connections for each. This reduces the risk of dropped messages and helps distribute inbound traffic more efficiently.
2. \*\*Using the Heartbeats Channel\*\*
The heartbeats channel sends periodic heartbeat messages to ensure the WebSocket connection remains active, especially when there are no frequent updates in other channels (e.g., illiquid markets). It is a best practice to subscribe to the heartbeats channel alongside other channels to prevent connections from closing due to inactivity.

## Example Heartbeats Subscription:

```python lines wrap theme={null}
subscribe_message = {
"type": "subscribe",
"channel": "heartbeats"
}
```
Including the heartbeats subscription ensures that the WebSocket connection stays open, even when there is a lack of updates on other subscribed channels.
