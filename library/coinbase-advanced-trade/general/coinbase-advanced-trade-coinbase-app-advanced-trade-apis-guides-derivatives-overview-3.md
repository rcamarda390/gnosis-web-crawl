---
title: "Global Derivatives Overview: Migration checklist"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/overview
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Global Derivatives Overview: Migration checklist."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-overview.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-overview-2.md
---

# Global Derivatives Overview

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/overview · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Global Derivatives Overview: Migration checklist.

## Migration checklist

Detailed auth, endpoint, and schema specifics are in the [Technical Guide](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-technical.md). This is the action list:
\*\*1. Update base URLs and move to JSON-RPC 2.0\*\*
\* REST https://drb.coinbase.com/api/v2
\* WebSocket wss://drb.coinbase.com/ws/api/v2
Each request carries a method, parameters object, ID, and protocol version. Use REST for request-response, WebSocket for live event-driven flows.
\*\*2. Keep your CDP API keys but add the new token exchange\*\*
Call public/auth with grant_type: coinbase_cdp, then cache and refresh the access token before it expires.
\*\*3. Update instrument names\*\*
Perpetuals become {BASE}_USDC-PERPETUAL (for example, BTC-PERP-INTX → BTC_USDC-PERPETUAL). Discover exact names via public/get_instruments.
\*\*4. Fund your derivatives account\*\*
Confirm collateral is in place via Coinbase before you trade.
\*\*5. Send numeric values as numbers\*\*
Prices and sizes are JSON numbers in and out; amount units follow the instrument.
\*\*6. Update order-type and time-in-force values\*\*
Switch to the new lowercase names. There is no good-til-time equivalent; use good-til-day or handle expiry yourself.
\*\*7. Refactor take-profit / stop-loss to OTOCO\*\*
Replace the single combined order with two linked exit orders.
\*\*8. Repoint production traffic\*\*
Move production traffic to the new gateway. The INTX endpoints no longer accept derivatives orders.

## FAQ

> [accordion] Do I need a separate trading account or API key?
>
> No. You keep your existing Coinbase (CDP) API key and authenticate to the new gateway with it. There is no separate account or key to create.
> [accordion] Can I still trade derivatives on the INTX endpoints?
>
> No. INTX perpetuals trading through the Advanced Trade API ended on October 1, 2026, with no parallel run. Trade on the new gateway.
> [accordion] What happened to my open orders and positions?
>
> Open orders were cancelled; re-place them on the new gateway. Positions and balances migrated automatically (settled and recreated on the new platform). See What happened at migration.
> [accordion] Is spot trading affected?
>
> No. Your spot integration is unchanged — spot API endpoints remain on api.coinbase.com. You can also place spot orders through the new gateway, which routes them to the same Coinbase Exchange order books. That path is optional and additive; there is nothing to migrate for spot.
> [accordion] How do I fund my derivatives account?
>
> Funding stays on Coinbase and is unchanged. See Funding above.
> [accordion] My GTT orders — what do I do?
>
> There is no good-til-time equivalent. Use good-til-day (expires at session end) or manage expiry client-side.
> [accordion] My stop-limit tracking broke after a trigger.
>
> Expected. The engine issues a new order ID after the stop triggers. Track both IDs.
> [accordion] My retry loop keeps getting disconnected.
>
> Expected. Rate-limit exhaustion disconnects you; it does not return a retryable HTTP 429. Implement credit-aware backoff.
> [accordion] Where do I get integration support?
>
> Contact your Coinbase account manager.
