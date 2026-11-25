---
title: "Make Your First Trade with the REST SDK"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/sdk-rest-api
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Make Your First Trade with the REST SDK."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-sdk-rest-api-2.md
---

# Make Your First Trade with the REST SDK

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/sdk-rest-api · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Make Your First Trade with the REST SDK.

This quickstart guide explains how to make a trade, from setup to execution, using the \*\*Advanced API Python REST Client\*\*.
This REST Client is a Python package that makes it easy to interact with the [REST API](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-rest-api.md).

## Introduction

See the SDK [README](https://github.com/coinbase/coinbase-advanced-py/blob/master/README.md) for detailed instructions, plus the full suite of SDK functions.
> [accordion] Full Code for this Quickstart
>
> ```python lines wrap theme={null}
> # This is a summary of all the code for this tutorial
> from coinbase.rest import RESTClient
> from json import dumps
> import math
>
> api_key = "organizations/{org_id}/apiKeys/{key_id}"
> api_secret = "-----BEGIN EC PRIVATE KEY-----\nYOUR PRIVATE KEY\n-----END EC PRIVATE KEY-----\n"
>
> client = RESTClient(api_key=api_key, api_secret=api_secret)
>
> product = client.get_product("BTC-USD")
> btc_usd_price = float(product["price"])
> adjusted_btc_usd_price = str(math.floor(btc_usd_price - (btc_usd_price \* 0.05)))
>
> order = client.limit_order_gtc_buy(
> client_order_id="00000002",
> product_id="BTC-USD",
> base_size="0.0002",
> limit_price=adjusted_btc_usd_price
> )
>
> if order['success']:
> order_id = order['success_response']['order_id']
> client.cancel_orders(order_ids=[order_id])
> else:
> error_response = order['error_response']
> print(error_response)
> ```

## Prerequisites

### Creating API Keys
To you use the SDK, you must first create your own [API key](https://docs.cdp.coinbase.com/coinbase-app/authentication-authorization/api-key-authentication.md) on the Coinbase Developer Platform (CDP).
### Installing the SDK
To install the Coinbase Advanced API Python SDK, run the following command in a terminal:
```
pip3 install coinbase-advanced-py
```

## Setting up your Client

Create a Python project with the following code we have set up for you. Replace the api_key and api_secret with your own [API key and Secret](https://docs.cdp.coinbase.com/coinbase-app/authentication-authorization/api-key-authentication.md).
```python lines wrap theme={null}
from coinbase.rest import RESTClient
from json import dumps
api_key = "organizations/{org_id}/apiKeys/{key_id}"
api_secret = "-----BEGIN EC PRIVATE KEY-----\nYOUR PRIVATE KEY\n-----END EC PRIVATE KEY-----\n"
client = RESTClient(api_key=api_key, api_secret=api_secret)
```
You are now ready to start sending out requests!

## Sending your First Request

Let's start by calling [List Accounts](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-accounts-list-accounts.md) to retrieve a list of authenticated accounts for the current user.
Optional parameters:
\* limit = A pagination limit with default of 49 and maximum of 250
\* cursor = Cursor used for pagination.
Add get_accounts to your code, using the same client you just created. This retrieves the accounts associated with the user account and immediately prints them in formatted JSON.
```python lines wrap theme={null}
accounts = client.get_accounts()
print(dumps(accounts.to_dict(), indent=2))
```
