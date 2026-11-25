---
title: "Coinbase Advanced API Python SDK: WebSocket Response Types"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/sdks/advanced-trade/python
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Coinbase Advanced API Python SDK: WebSocket Response Types."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-sdks-advanced-trade-python.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-sdks-advanced-trade-python-4.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-sdks-advanced-trade-python-6.md
---

# Coinbase Advanced API Python SDK

> Source: https://docs.cdp.coinbase.com/sdks/advanced-trade/python · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Coinbase Advanced API Python SDK: WebSocket Response Types.

## WebSocket Response Types

For your convenience, we have provided a custom, built-in WebSocket response type object to help interact with our WebSocket feeds more easily.
Simply import it from the same module as you do the WSClient:

```
from coinbase.websocket import WSClient, WebsocketResponse
```

Assume we simply want the price feed for BTC-USD and ETH-USD.
Like we did in previous steps, we subscribe to the ticker channel and include 'BTC-USD' and 'ETH-USD' in the product_ids list.
As the data comes through, it is passed into the on_message function. From there, we use it to build the WebsocketResponse object.

Using said object, we can now extract only the desired parts. In our case, we retrieve and print only the product_id and price fields, resulting in a cleaner feed.

```
from coinbase.websocket import WSClient, WebsocketResponse

def on_message(msg):
    ws_object = WebsocketResponse(json.loads(msg))
    if ws_object.channel == "ticker" :
        for event in ws_object.events:
            for ticker in event.tickers:
                print(ticker.product_id + ": " + ticker.price)

client.open()
client.subscribe(product_ids=["BTC-USD", "ETH-USD"], channels=["ticker"])
time.sleep(10)
client.unsubscribe(product_ids=["BTC-USD", "ETH-USD"], channels=["ticker"])
client.close()
```

#### Avoiding errors

In the example, note how we first checked if ws_object.channel == "ticker".
Since each channel's event field has a unique structure and set of fields, it's important to ensure that the fields we access are actually present in the object.
For example, if we were to subscribe to the user channel and try to access a field that does not exist in it, such as the tickers field, we would be met with an error.

Therefore, we urge users to reference our documentation, which outlines the JSON object that each channel will return.

## Global Derivatives Clients

From October 1, 2026, Global Derivatives on Coinbase Advanced Trade run on a Deribit-powered gateway instead of INTX. The gateway uses JSON-RPC 2.0 over REST and WebSocket. The coinbase.deribit package has a client for each, and both use the same CDP API keys as the rest of the SDK. Spot and US Derivatives stay on RESTClient and WSClient.

Each gateway method is a typed method on the client. private/buy becomes private_buy. Pass optional parameters by keyword. Typed methods return response objects, so read the payload from .result.

## Global Derivatives REST Client

```
from coinbase.deribit import DeribitRetailClient

client = DeribitRetailClient(api_key=api_key, api_secret=api_secret)

ticker = client.public_ticker(instrument_name="BTC_USDC-PERPETUAL")
print(ticker.result.mark_price)

positions = client.private_get_positions(currency="USDC")

order = client.private_buy(
    instrument_name="BTC_USDC-PERPETUAL",
    amount=0.0001,
    type="limit",
    price=60000,
    post_only=True,
    label="my-order-1",
)
print(order.result.order.order_id)
```

Public methods work without keys: DeribitRetailClient(). To call a gateway method that has no typed wrapper, use client.call("private/some_method", {...}).
