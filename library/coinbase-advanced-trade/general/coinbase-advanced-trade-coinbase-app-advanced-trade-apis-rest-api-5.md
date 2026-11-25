---
title: "Advanced Trade REST Endpoints: Advanced Trade REST Endpoints (continued 8)"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/rest-api
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Advanced Trade REST Endpoints: Advanced Trade REST Endpoints (continued 8)."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-rest-api.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-rest-api-4.md
---

# Advanced Trade REST Endpoints

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/rest-api · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Advanced Trade REST Endpoints: Advanced Trade REST Endpoints (continued 8).

## Advanced Trade REST Endpoints (continued 8)

> | private/get_positions | All open positions |
> | private/change_margin_model | Change the margin model |
> | private/get_access_log | API access log |
> | private/get_transaction_log | Transaction log |
> | private/get_settlement_history_by_currency | Settlements for a currency |
> | private/get_settlement_history_by_instrument | Settlements for an instrument |
> | private/simulate_portfolio | Simulated portfolio margin |
> | private/pme/simulate | Portfolio-margin risk matrix |
> | private/enable_cancel_on_disconnect | Enable cancel-on-disconnect |
> | private/disable_cancel_on_disconnect | Disable cancel-on-disconnect |
> | private/get_cancel_on_disconnect | Cancel-on-disconnect setting |
> | private/create_combo | Create a combo |
> | private/get_leg_prices | Prices for each instrument in a combo |
> | private/create_block_rfq | Create a Block RFQ |
> | private/cancel_block_rfq | Cancel a Block RFQ |
> | private/accept_block_rfq | Accept a Block RFQ quote |
> | private/cancel_block_rfq_trigger | Cancel a Block RFQ trigger |
> | private/get_block_rfqs | Block RFQs for the user |
> | private/add_block_rfq_quote | Quote a Block RFQ |
> | private/edit_block_rfq_quote | Edit a Block RFQ quote |
> | private/cancel_block_rfq_quote | Cancel a Block RFQ quote |
> | private/cancel_all_block_rfq_quotes | Cancel all Block RFQ quotes |
> | private/get_block_rfq_quotes | Open Block RFQ quotes |
> | private/get_block_rfq_makers | Available Block RFQ makers |
> | private/get_block_rfq_user_info | Block RFQ identity and rating |
> | private/execute_block_trade | Execute a block trade |
> | private/verify_block_trade | Verify a block trade |
> | private/approve_block_trade | Approve a pending block trade |
> | private/reject_block_trade | Reject a pending block trade |
> | private/simulate_block_trade | Simulate a block trade |
> | private/invalidate_block_trade_signature | Invalidate a block-trade signature |
> | private/get_block_trade | One block trade |

## Advanced Trade REST Endpoints (continued 9)

> | private/get_block_trades | The user's block trades |
> | private/get_block_trade_requests | Pending block-trade requests |
> | private/get_broker_trades | Broker block trades |
> | private/get_broker_trade_requests | Broker block-trade requests |
>
> #### Notes
>
> \* Send JSON-RPC 2.0 in the request body. The method name goes in method.
> \* Same URL as the public methods. Call public/auth with a CDP JWT, then send the returned access token as Authorization: Bearer on each private method. See the [Technical Migration Guide](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-technical.md).
> \* These methods also run on the main WebSocket (wss://drb.coinbase.com/ws/api/v2). They are not available on the public streams host.
> \* Subscribe methods are WebSocket-only. See [WebSocket Endpoints](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-endpoints.md).
