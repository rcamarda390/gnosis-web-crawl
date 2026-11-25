---
title: "Advanced Trade WebSocket Overview: Websocket Code Samples (cont. 2)"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/websocket/websocket-overview
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Advanced Trade WebSocket Overview: Websocket Code Samples (cont. 2)."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-overview.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-overview-2.md
---

# Advanced Trade WebSocket Overview

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/websocket/websocket-overview · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Advanced Trade WebSocket Overview: Websocket Code Samples (cont. 2).

## Websocket Code Samples (cont. 2)

> "ticker_batch": "ticker_batch",
> "status": "status",
> "market_trades": "market_trades",
> "candles": "candles",
> }
>
> WS_API_URL = "wss://advanced-trade-ws.coinbase.com"
>
> def sign_with_jwt(message, channel, products=[]):
> payload = {
> "iss": "coinbase-cloud",
> "nbf": int(time.time()),
> "exp": int(time.time()) + 120,
> "sub": API_KEY,
> }
> headers = {
> "kid": API_KEY,
> "nonce": hashlib.sha256(os.urandom(16)).hexdigest()
> }
> token = jwt.encode(payload, SIGNING_KEY, algorithm=ALGORITHM, headers=headers)
> message['jwt'] = token
> return message
>
> def on_message(ws, message):
> data = json.loads(message)
> with open("Output1.txt", "a") as f:
> f.write(json.dumps(data) + "\n")
>
> def subscribe_to_products(ws, products, channel_name):
> message = {
> "type": "subscribe",
> "channel": channel_name,
> "product_ids": products
> }
> signed_message = sign_with_jwt(message, channel_name, products)
> ws.send(json.dumps(signed_message))
>
> def unsubscribe_to_products(ws, products, channel_name):
> message = {
> "type": "unsubscribe",
> "channel": channel_name,
> "product_ids": products
> }
> signed_message = sign_with_jwt(message, channel_name, products)
> ws.send(json.dumps(signed_message))
>
> def on_open(ws):
> products = ["BTC-USD"]
> subscribe_to_products(ws, products, CHANNEL_NAMES["level2"])
>
> def start_websocket():
> ws = websocket.WebSocketApp(WS_API_URL, on_open=on_open, on_message=on_message)
> ws.run_forever()
>
> def main():
> ws_thread = threading.Thread(target=start_websocket)
> ws_thread.start()
>
> sent_unsub = False
> start_time = datetime.utcnow()
>
> try:
> while True:
> if (datetime.utcnow() - start_time).total_seconds() > 5 and not sent_unsub:
> # Unsubscribe after 5 seconds
> ws = websocket.create_connection(WS_API_URL)
> unsubscribe_to_products(ws, ["BTC-USD"], CHANNEL_NAMES["level2"])
> ws.close()
> sent_unsub = True
> time.sleep(1)
> except Exception as e:
> print(f"Exception: {e}")
>
> if __name__ == "__main__":
> main()
>
> ```

## Sending Messages without API Keys

### Subscribing
```json lines wrap theme={null}
// Request
// Subscribe to ETH-USD and ETH-EUR with the level2 channel
{
"type": "subscribe",
"product_ids": ["ETH-USD", "ETH-EUR"],
"channel": "level2"
}
```
### Unsubscribing
```json lines wrap theme={null}
// Request
{
"type": "unsubscribe",
"product_ids": ["ETH-USD", "ETH-EUR"],
"channel": "level2"
}
```

## Sequence Numbers

Most feed messages contain a sequence number. Sequence numbers are increasing integer values for each product, with each new message being exactly one sequence number greater than the one before it.
Sequence numbers that are \*greater than one integer value\* from the previous number indicate that a message has been dropped. Sequence numbers that are \*less\* than the previous number can be ignored or represent a message that has arrived out of order.
In either situation you may need to perform logic to make sure your system is in the correct state.
> [!WARNING]
>
> Even though a WebSocket connection is over TCP, the WebSocket servers receive market data in a manner that can result in dropped messages. Your feed consumer should be designed to handle sequence gaps and out of order messages, or should use channels that guarantee delivery of messages.
> [!TIP]
>
> To guarantee that messages are delivered and your order book is in sync, consider using the [level2 channel](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-websocket-level2.md).
\*\*See Also:\*\*
\* [WebSocket Endpoints](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-endpoints.md)
\* [WebSocket Rate Limits](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-rate-limits.md)
