---
title: "Level 2 order book"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/websocket/level2
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Level 2 order book."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-websocket-level2-2.md
---

# Level 2 order book

> Source: https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/websocket/level2 · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Level 2 order book.

> Guarantees delivery of all updates and is the easiest way to keep an order
book snapshot in sync. Subscribe with channel level2; received messages
carry channel l2_data. new_quantity is the updated size at a price level
(not a delta); a value of "0" means the level can be removed.
