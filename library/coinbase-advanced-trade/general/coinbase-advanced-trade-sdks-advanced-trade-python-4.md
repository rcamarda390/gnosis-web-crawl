---
title: "Coinbase Advanced API Python SDK: Catching WebSocket Exceptions"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/sdks/advanced-trade/python
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Coinbase Advanced API Python SDK: Catching WebSocket Exceptions."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-sdks-advanced-trade-python.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-sdks-advanced-trade-python-3.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-sdks-advanced-trade-python-5.md
---

# Coinbase Advanced API Python SDK

> Source: https://docs.cdp.coinbase.com/sdks/advanced-trade/python · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Coinbase Advanced API Python SDK: Catching WebSocket Exceptions.

## Catching WebSocket Exceptions

The WebSocket API client will raise exceptions if it encounters an error. On forced disconnects it will raise a WSClientConnectionClosedException, otherwise it will raise a WSClientException.

NOTE: Errors on forced disconnects, or within logic in the message handler, will not be automatically raised since this will be running on its own thread.

We provide the sleep_with_exception_check and run_forever_with_exception_check methods to allow you to catch these exceptions. sleep_with_exception_check will sleep for the specified number of seconds, and will check for any exception raised during that time. run_forever_with_exception_check will run forever, checking for exceptions every second. For example:

```
from coinbase.websocket import (WSClient, WSClientConnectionClosedException,
                                WSClientException)

client = WSClient(api_key=api_key, api_secret=api_secret, on_message=on_message)

try:
    client.open()
    client.subscribe(product_ids=["BTC-USD", "ETH-USD"], channels=["ticker", "heartbeats"])
    client.run_forever_with_exception_check()
except WSClientConnectionClosedException as e:
    print("Connection closed! Retry attempts exhausted.")
except WSClientException as e:
    print("Error encountered!")
```

This code will open the connection, subscribe to the ticker and heartbeat channels for BTC-USD and ETH-USD, and will sleep forever, checking for exceptions every second. If an exception is raised, it will be caught and handled appropriately.

If you only want to run for 5 seconds, you can use sleep_with_exception_check:

```
client.sleep_with_exception_check(sleep=5)
```

Note that if the automatic reconnection fails after the retry limit is reached, a WSClientConnectionClosedException will be raised.

If you wish to implement your own reconnection logic, you can catch the WSClientConnectionClosedException and handle it appropriately. For example:

## Catching WebSocket Exceptions (cont. 1)

```
client = WSClient(api_key=api_key, api_secret=api_secret, on_message=on_message, retry=False)

def connect_and_subscribe():
    try:
        client.open()
        client.subscribe(product_ids=["BTC-USD", "ETH-USD"], channels=["ticker", "heartbeats"])
        client.run_forever_with_exception_check()
    except WSClientConnectionClosedException as e:
        print("Connection closed! Sleeping for 20 seconds before reconnecting...")
        time.sleep(20)
        connect_and_subscribe()
```

## Async WebSocket Client

The functions described above handle the asynchronous nature of WebSocket connections for you. However, if you wish to handle this yourself, you can use the async_open, async_subscribe, async_unsubscribe, and async_close methods.

We similarly provide async channel specific methods for subscribing and unsubscribing such as ticker_async, ticker_unsubscribe_async, etc.
