---
title: "User orders and positions"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/websocket/user
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use User orders and positions."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-websocket-user-2.md
---

# User orders and positions

> Source: https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/websocket/user · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use User orders and positions.

> Authenticated. Sends updates on a user's open orders and current
positions, including all subsequent updates. This is the only channel that
accepts -USDC product IDs.
One connection per user. product_ids is optional; omit it for all products.
To add products, unsubscribe and open a new connection with the expanded list.
Open orders arrive in the snapshot batched by 50. The first message with fewer
than 50 orders is the last of that snapshot.
