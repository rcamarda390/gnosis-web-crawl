---
title: "Listen for Order Updates with the WebSocket SDK: Running the Client for 10 Seconds"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/sdk-websocket
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Listen for Order Updates with the WebSocket SDK: Running the Client for 10 Seconds."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-sdk-websocket.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-sdk-websocket-3.md
---

# Listen for Order Updates with the WebSocket SDK

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/sdk-websocket · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Listen for Order Updates with the WebSocket SDK: Running the Client for 10 Seconds.

## Running the Client for 10 Seconds

The above code only runs once and then exits. Use the sleep_with_exception_check method to run the client for a specified number of seconds. This method checks for exceptions every second, and exits if an exception is raised.
Run the following code to keep the client open for 10 seconds. It prints all of the messages it receives, then closes the connection:
```python lines wrap theme={null}
def on_message(msg):
print(msg)
ws_client = WSClient(api_key=api_key, api_secret=api_secret, on_message=on_message, verbose=True)
ws_client.open()
ws_client.subscribe(["BTC-USD"], ["heartbeats", "ticker"])
ws_client.sleep_with_exception_check(10)
ws_client.close()
```

## Running the Client Indefinitely

To keep the client open indefinitely, use the run_forever_with_exception_check method. This method runs the client forever, and exits if an exception is raised.
```python lines wrap theme={null}
def on_message(msg):
print(msg)
ws_client = WSClient(api_key=api_key, api_secret=api_secret, on_message=on_message, verbose=True)
ws_client.open()
ws_client.subscribe(["BTC-USD"], ["heartbeats", "ticker"])
ws_client.run_forever_with_exception_check()
```

## Listening for Order Updates

Now let’s get a bit more... \*advanced!\*
In this final section, we integrate both the REST and WebSocket APIs to:
1. Place a limit-buy order 5% below said price (in the [REST SDK tutorial](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-sdk-rest-api.md)).
2. Subscribe to the [user channel](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-websocket-user.md) for updates on a Limit order.
3. Print when the order is filled.

## Placing an Order 5% below Price

This section assumes that you used the REST SDK Client to [place a limit-buy order](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-sdk-rest-api.md) 5% below the current price of a product.
