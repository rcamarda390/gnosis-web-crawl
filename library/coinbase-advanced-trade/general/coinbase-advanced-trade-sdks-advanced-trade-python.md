---
title: "Coinbase Advanced API Python SDK"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/sdks/advanced-trade/python
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Coinbase Advanced API Python SDK."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-sdks-advanced-trade-python-2.md
---

# Coinbase Advanced API Python SDK

> Source: https://docs.cdp.coinbase.com/sdks/advanced-trade/python · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Coinbase Advanced API Python SDK.

Welcome to the official Coinbase Advanced API Python SDK. This python project was created to allow coders to easily plug into the Coinbase Advanced API.
This SDK also supports easy connection to the Coinbase Advanced Trade WebSocket API, and to Global Derivatives through the Deribit-powered gateway.

Coinbase Advanced Trade offers a comprehensive API for traders, providing access to real-time market data, order management, and execution. Elevate your trading strategies and develop sophisticated solutions using our powerful tools and features.

For thorough documentation of all available functions, refer to the following link: https://coinbase.github.io/coinbase-advanced-py

## Installation

```
pip3 install coinbase-advanced-py
```

## Coinbase Developer Platform (CDP) API Keys

This SDK uses Cloud Developer Platform (CDP) API keys. To use this SDK, you will need to create a CDP API key and secret by following the instructions here.
Make sure to save your API key and secret in a safe place. You will not be able to retrieve your secret again.

Ed25519 is the recommended key type. The SDK also supports ECDSA for existing keys. The key type is auto-detected and the correct JWT signing algorithm (EdDSA or ES256) is selected automatically. Accepted formats:

* Ed25519 — PKCS8 PEM (-----BEGIN PRIVATE KEY-----), or raw base64 (32-byte seed or 64-byte seed||pubkey as downloaded from the CDP portal)
* ECDSA — SEC1 PEM (-----BEGIN EC PRIVATE KEY-----)

WARNING: We do not recommend that you save your API secrets directly in your code outside of testing purposes. Best practice is to use a secrets manager and access your secrets that way. You should be careful about exposing your secrets publicly if posting code that leverages this library.

Optional: Set your API key and secret in your environment (make sure to put these in quotation marks). For example, with an Ed25519 key:

```
export COINBASE_API_KEY="organizations/{org_id}/apiKeys/{key_id}"
export COINBASE_API_SECRET="YOUR_BASE64_ENCODED_ED25519_PRIVATE_KEY"
```

Or with an ECDSA key:

```
export COINBASE_API_KEY="organizations/{org_id}/apiKeys/{key_id}"
export COINBASE_API_SECRET="-----BEGIN EC PRIVATE KEY-----\nYOUR PRIVATE KEY\n-----END EC PRIVATE KEY-----\n"
```

## REST API Client

In your code, import the RESTClient class and instantiate it:

```
from coinbase.rest import RESTClient

client = RESTClient() # Uses environment variables for API key and secret
```

If you did not set your API key and secret in your environment, you can pass them in as arguments:

```
from coinbase.rest import RESTClient

api_key = "organizations/{org_id}/apiKeys/{key_id}"
api_secret = "-----BEGIN EC PRIVATE KEY-----\nYOUR PRIVATE KEY\n-----END EC PRIVATE KEY-----\n"

client = RESTClient(api_key=api_key, api_secret=api_secret)
```

After creating your API key, a json file will be downloaded to your computer. It's possible to pass in the path to this file as an argument:

```
client = RESTClient(key_file="path/to/cdp_api_key.json")
```

We also support passing a file-like object as the key_file argument:

```
from io import StringIO
client = RESTClient(key_file=StringIO('{"name": "key-name", "privateKey": "private-key"}'))
```

You can also set a timeout in seconds for your REST requests like so:

```
client = RESTClient(api_key=api_key, api_secret=api_secret, timeout=5)
```

## Using the REST Client

You are able to use any of the API hooks to make calls to the Coinbase API. For example:

```
from json import dumps

accounts = client.get_accounts()
print(dumps(accounts.to_dict(), indent=2))

order = client.market_order_buy(client_order_id="clientOrderId", product_id="BTC-USD", quote_size="1")
print(dumps(order.to_dict(), indent=2))
```

This code calls the get_accounts and market_order_buy endpoints.

TIP: Setting client_order_id to the empty string will auto generate a unique client_order_id per call.
However, this will remove the intended safeguard of accidentally placing duplicate orders.

Refer to the Advanced API Reference for detailed information on each exposed endpoint.
Look in the coinbase.rest module to see the API hooks that are exposed.
