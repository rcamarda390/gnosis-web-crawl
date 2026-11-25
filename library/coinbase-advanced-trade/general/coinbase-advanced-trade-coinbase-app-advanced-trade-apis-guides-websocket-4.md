---
title: "Advanced Trade WebSockets. Setup, Authentication, and Subscriptions: 4. WebSocket Channels Overview"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/websocket
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Advanced Trade WebSockets. Setup, Authentication, and Subscriptions: 4. WebSocket Channels Overview."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-websocket.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-websocket-3.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-websocket-5.md
---

# Advanced Trade WebSockets. Setup, Authentication, and Subscriptions

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/websocket · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Advanced Trade WebSockets. Setup, Authentication, and Subscriptions: 4. WebSocket Channels Overview.

## 4. WebSocket Channels Overview

Coinbase’s Advanced Trade WebSockets offer various channels that provide real-time market data and user-specific information. This section gives an overview of the available channels, indicates which channels require authentication, and provides sample code to subscribe and unsubscribe from these channels.

## Which Channels Require Authentication?

\* Public Channels (No Authentication Required): These channels are used to receive market data and do not require authentication. They include:
\* level2
\* ticker
\* ticker\_batch
\* candles
\* heartbeats
\* market\_trades
\* status
\* Private Channels (JWT Authentication Required): These channels provide user-specific data and require the inclusion of a valid JWT token in the subscription message. They include:
\* user
\* futures\_balance\_summary

## Sample Code for Subscriptions

Below are examples of how to subscribe to and unsubscribe from various channels using Python. These examples demonstrate both public and private channels.

## Subscribing to a Public Channel (e.g., Ticker Channel)

Public channels do not require authentication, so you can simply send a subscription message after establishing the WebSocket connection.
```python lines wrap theme={null}
import websocket
import json
def on_open(ws):
# Subscribe to the ticker channel for BTC-USD
subscribe_message = {
"type": "subscribe",
"product_ids": ["BTC-USD"],
"channel": "ticker"
}
ws.send(json.dumps(subscribe_message))
print("Subscribed to BTC-USD ticker channel")
# Set up WebSocket connection
ws = websocket.WebSocketApp("wss://advanced-trade-ws.coinbase.com", on_open=on_open)
ws.run_forever()
```

## Subscribing to a Private Channel (e.g., User Channel)

Private channels require a JWT for authentication. Use the following code to subscribe to the user channel:
```python lines wrap theme={null}
import websocket
import json
def on_open(ws):
jwt_token = generate_jwt() # Replace with your JWT generation logic
# Subscribe to the user channel
subscribe_message = {
"type": "subscribe",
"channel": "user",
"product_ids": ["BTC-USD"],
"jwt": jwt_token
}
ws.send(json.dumps(subscribe_message))
print("Subscribed to user channel for BTC-USD")
# Set up WebSocket connection
ws = websocket.WebSocketApp("wss://advanced-trade-ws-user.coinbase.com", on_open=on_open)
ws.run_forever()
```

## Unsubscribing from a Channel

To unsubscribe from a channel, send a message similar to the subscription message but with "type": "unsubscribe". You can unsubscribe from either public or private channels using this format.
Example: Unsubscribing from the Ticker Channel
```python lines wrap theme={null}
def unsubscribe(ws):
unsubscribe_message = {
"type": "unsubscribe",
"product_ids": ["BTC-USD"],
"channel": "ticker"
}
ws.send(json.dumps(unsubscribe_message))
print("Unsubscribed from BTC-USD ticker channel")
```

## Example in JavaScript for Subscribing to a Channel

If developers are using JavaScript, they can use the ws library in a Node.js environment to subscribe to a WebSocket channel. Here’s how to subscribe to the ticker channel:
```javascript lines wrap theme={null}
const WebSocket = require('ws');
const ws = new WebSocket('wss://advanced-trade-ws.coinbase.com');
ws.on('open', function open() {
const subscribeMessage = JSON.stringify({
type: "subscribe",
product_ids: ["BTC-USD"],
channel: "ticker"
});
ws.send(subscribeMessage);
console.log("Subscribed to BTC-USD ticker channel");
});
ws.on('message', function incoming(data) {
console.log(`Received: ${data}`);
});
```
