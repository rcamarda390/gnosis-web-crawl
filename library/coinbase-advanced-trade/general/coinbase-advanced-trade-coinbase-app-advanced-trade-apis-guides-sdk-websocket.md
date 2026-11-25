---
title: "Listen for Order Updates with the WebSocket SDK"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/sdk-websocket
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Listen for Order Updates with the WebSocket SDK."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-sdk-websocket-2.md
---

# Listen for Order Updates with the WebSocket SDK

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/sdk-websocket · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Listen for Order Updates with the WebSocket SDK.

This quickstart explains how to set up and subscribe to WebSocket channels with the \*\*Advanced API Python WebSocket Client\*\*.
This WebSocket Client is a Python package that makes it easy to interact with the [WebSocket API](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-overview.md).

## Introduction

> [!TIP]
>
> Consider going through the [REST SDK quickstart](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-sdk-rest-api.md) first as it is referenced in this tutorial.
See the SDK [README](https://github.com/coinbase/coinbase-advanced-py/blob/master/README.md) for detailed instructions, plus the full suite of SDK functions.

## Prerequisites

### Creating API Keys
To you use the SDK, you must first create your own [API key](https://docs.cdp.coinbase.com/coinbase-app/authentication-authorization/api-key-authentication.md) on the Coinbase Developer Platform (CDP).
### Installing the SDK
To install the Coinbase Advanced API Python SDK, run the following command in a terminal:
```
pip3 install coinbase-advanced-py
```

## Setting up your Client

Create a Python project with the following code we have set up for you. Replace the api_key and api_secret with your own CDP API Key and Secret.
You must specify an on_message function that is called when a message is received from the WebSocket API. This function takes in a single argument, which is the raw message received from the WebSocket API.
In the following example, we simply print the message to the console.
```python lines wrap theme={null}
from coinbase.websocket import WSClient
api_key = "organizations/{org_id}/apiKeys/{key_id}"
api_secret = "-----BEGIN EC PRIVATE KEY-----\nYOUR PRIVATE KEY\n-----END EC PRIVATE KEY-----\n"
def on_message(msg):
print(msg)
ws_client = WSClient(api_key=api_key, api_secret=api_secret, on_message=on_message, verbose=True)
```
You are now ready to start subscribing to channels!
### WebSocket User API Client
We offer a WebSocket User API client that allows you to connect to the Coinbase Advanced Trade WebSocket [heartbeats channel](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-websocket-heartbeats.md), [user channel](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-websocket-user.md) and [futures\_balance\_summary channel](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-websocket-futures-balance-summary.md).
In your code, import the WSUserClient class instead of WSClient.
```python lines wrap theme={null}
from coinbase.websocket import WSUserClient
api_key = "organizations/{org_id}/apiKeys/{key_id}"
api_secret = "-----BEGIN EC PRIVATE KEY-----\nYOUR PRIVATE KEY\n-----END EC PRIVATE KEY-----\n"
def on_message(msg):
print(msg)
client = WSUserClient(api_key=api_key, api_secret=api_secret, on_message=on_message, verbose=True)
```

## Subscribing to your First Channels

Let's start by opening a connection to the WebSocket API. Add the following call to open to your code, using the same client you just created.
```python lines wrap theme={null}
ws_client.open()
```
With an open connection, you can now subscribe to channels.
\* The [Heartbeats](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-websocket-heartbeats.md) channel receives heartbeats messages for specific products every second, which is used to keep the connection alive.
\* The [Ticker](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-websocket-ticker.md) channel provides real-time price updates every time a match happens for a given product.
Using your same client, send the following message to subscribe to the heartbeats and ticker channels for the BTC-USD product. The received message is printed to the console.
```python lines wrap theme={null}
ws_client.subscribe(["BTC-USD"], ["heartbeats", "ticker"])
```
