---
title: "Coinbase Advanced API Python SDK: Global Derivatives WebSocket Client"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/sdks/advanced-trade/python
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Coinbase Advanced API Python SDK: Global Derivatives WebSocket Client."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-sdks-advanced-trade-python.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-sdks-advanced-trade-python-5.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-sdks-advanced-trade-python-7.md
---

# Coinbase Advanced API Python SDK

> Source: https://docs.cdp.coinbase.com/sdks/advanced-trade/python · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Coinbase Advanced API Python SDK: Global Derivatives WebSocket Client.

## Global Derivatives WebSocket Client

The gateway has two WebSocket hosts, and DeribitRetailWSClient picks one based on whether you pass keys:

* Without keys, it connects to the market data host. Subscribe to channels such as ticker, book and trades here.
* With keys, it connects to the trading host. Use it for user.* channels, WebSocket-only methods such as heartbeats and cancel-on-disconnect, and any other RPC.

```
from coinbase.deribit import DeribitRetailWSClient

def on_message(data, channel):
    print(channel, data)

market_data = DeribitRetailWSClient(api_key=None, api_secret=None)
market_data.open()
market_data.subscribe(["ticker.BTC_USDC-PERPETUAL.100ms"], on_message)

with DeribitRetailWSClient(api_key=api_key, api_secret=api_secret) as trading:
    trading.subscribe(["user.orders.BTC_USDC-PERPETUAL.raw"], on_message)
    trading.private_get_open_orders()
```

Like the other clients, DeribitRetailWSClient reads COINBASE_API_KEY and COINBASE_API_SECRET from the environment, so pass api_key=None, api_secret=None for a market data client if those are set.

Callbacks run on the client's reader thread, so keep them short and don't call RPC methods from inside them. The client re-authenticates before the token expires. If the connection drops, it reconnects and restores your subscriptions. If the gateway doesn't accept a channel, subscribe raises DeribitSubscriptionError.

The SDK never resends an order after a connection drops. A call that was in flight raises DeribitConnectionError. Give each order a label, then check it with private_get_order_state_by_label before retrying.

JSON-RPC errors raise DeribitRPCError or one of its subclasses: DeribitRateLimitError, DeribitInsufficientFundsError, DeribitInvalidParamsError or DeribitMatchingQueueFullError. Authentication failures raise DeribitAuthError.

## Migrating from INTX Perpetuals

The INTX perpetuals methods on RESTClient still send requests. When the server rejects one, the SDK logs which Global Derivatives method to use instead, then raises the original HTTPError.

| INTX method | Global Derivatives method |
| --- | --- |
| get_perps_portfolio_summary | private_get_account_summary |
| get_perps_portfolio_balances | private_get_account_summaries |
| list_perps_positions | private_get_positions |
| get_perps_position | private_get_position |
| opt_in_or_out_multi_asset_collateral | private_change_margin_model |
| allocate_portfolio | private_submit_transfer_between_subaccounts |
| create_order on a -PERP-INTX product | private_buy or private_sell |
| close_position on a -PERP-INTX product | private_close_position |

Instrument names follow the gateway format, for example BTC_USDC-PERPETUAL.

## Debugging the Clients

You can enable debug logging for the REST and WebSocket clients by setting the verbose variable to True when initializing the clients. This will log useful information throughout the lifecycle of the REST request or WebSocket connection, and is highly recommended for debugging purposes.

```
rest_client = RESTClient(api_key=api_key, api_secret=api_secret, verbose=True)

ws_client = WSClient(api_key=api_key, api_secret=api_secret, on_message=on_message, verbose=True)
```
