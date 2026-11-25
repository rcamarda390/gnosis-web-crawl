---
title: "Coinbase Advanced API Python SDK: Custom Response Objects"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/sdks/advanced-trade/python
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Coinbase Advanced API Python SDK: Custom Response Objects."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-sdks-advanced-trade-python.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-sdks-advanced-trade-python-3.md
---

# Coinbase Advanced API Python SDK

> Source: https://docs.cdp.coinbase.com/sdks/advanced-trade/python · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Coinbase Advanced API Python SDK: Custom Response Objects.

## Custom Response Objects

Endpoints will return corresponding, custom class objects. This allows you to retrieve response object fields using dot-notation. Here is an example of how you can access a product's price via the Get Product endpoint:

```
product = client.get_product("BTC-USD")
print(product.price)
```

Dot-notation is only available for fields that are defined. Although all higher-level fields have been defined, not every nested field has. Fields that are not defined are still accessible using standard bracket notation.

For example, we make a call to List Accounts. We take the first account from the defined accounts field and access the defined available_balance field. Despite its nested fields not being explicitly defined and inaccessible via dot-notation, we can still access them manually using bracket notation, like:

```
accounts = client.get_accounts()
print(accounts.accounts[0].available_balance['value'])
```

## Passing in additional parameters

Use kwargs to pass in any additional parameters. For example:

```
kwargs = {
    "param1": 10,
    "param2": "mock_param"
}
product = client.get_product(product_id="BTC-USD", **kwargs)
```

## Generic REST Calls

You can make generic REST calls using the get, post, put, and delete methods. For example:

```
market_trades = client.get("/api/v3/brokerage/products/BTC-USD/ticker", params={"limit": 5})

portfolio = client.post("/api/v3/brokerage/portfolios", data={"name": "TestPortfolio"})
```

Here we are calling the GetMarketTrades and CreatePortfolio endpoints through the generic REST functions.
Once again, the built-in way to query these through the SDK would be:

```
market_trades = client.get_market_trades(product_id="BTC-USD", limit=5)

portfolio = client.create_portfolio(name="TestPortfolio")
```

## Rate Limit Response Headers

The Advanced API returns useful rate limit information in the response headers as detailed in our documentation. By initializing the RESTClient with the rate_limit_headers field set to True, as shown below, these headers will be appended as fields to the API response body:

```
client = RESTClient(api_key=api_key, api_secret=api_secret, rate_limit_headers=True)
```

## WebSocket API Client

We offer a WebSocket API client that allows you to connect to the Coinbase Advanced Trade WebSocket API.
Refer to the Advanced Trade WebSocket Channels page for detailed information on each offered channel.

In your code, import the WSClient class and instantiate it. The WSClient requires an API key and secret to be passed in as arguments. You can also use a key file or environment variables as described in the RESTClient instructions above.

You must specify an on_message function that will be called when a message is received from the WebSocket API. This function must take in a single argument, which will be the raw message received from the WebSocket API. For example:

```
from coinbase.websocket import WSClient

api_key = "organizations/{org_id}/apiKeys/{key_id}"
api_secret = "-----BEGIN EC PRIVATE KEY-----\nYOUR PRIVATE KEY\n-----END EC PRIVATE KEY-----\n"

def on_message(msg):
    print(msg)

client = WSClient(api_key=api_key, api_secret=api_secret, on_message=on_message)
```

In this example, the on_message function simply prints the message received from the WebSocket API.

You can also set a timeout in seconds for your WebSocket connection, as well as a max_size in bytes for the messages received from the WebSocket API.

```
client = WSClient(api_key=api_key, api_secret=api_secret, on_message=on_message, timeout=5, max_size=65536) # 64 KB max_size
```

Other configurable fields are the on_open and on_close functions. If provided, these are called when the WebSocket connection is opened or closed, respectively. For example:

```
def on_open():
    print("Connection opened!")

client = WSClient(api_key=api_key, api_secret=api_secret, on_message=on_message, on_open=on_open)
```
