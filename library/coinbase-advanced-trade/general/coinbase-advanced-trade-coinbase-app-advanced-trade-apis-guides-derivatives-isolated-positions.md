---
title: "Isolated Positions API Guide"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/isolated-positions
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Isolated Positions API Guide."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-isolated-positions-2.md
---

# Isolated Positions API Guide

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/isolated-positions · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Isolated Positions API Guide.

> Learn how to manage isolated positions with the Global Derivatives JSON-RPC API.
Isolated margin confines risk to the collateral allocated to one position.
Isolated orders and positions are owned by managed subaccounts that the API
provisions on demand and hides from account listings unless you ask for them
with include_isolated: true.
This guide covers the behavior that differs from cross-margin trading and how
to integrate against the JSON-RPC API. Examples use SOL_USDC-PERPETUAL.
123456 stands for a discovered integer subaccount ID; subaccount_id is an
integer on the wire, not a string.

## 1. How isolated margin works

Four behaviors differ from ordinary cross trading. Read these before the
walkthrough; most integration bugs come from assuming one of them away.

## 1.1 The API provisions hidden subaccounts for you

You never create an isolated subaccount yourself. Sending [private/buy](https://docs.cdp.coinbase.com/api-reference/trading/private-buy) or
[private/sell](https://docs.cdp.coinbase.com/api-reference/trading/private-sell) from the main account with isolated: true:
1. claims a free isolated subaccount (slot) or creates one if none is free,
2. binds it to the requested instrument,
3. places the order under that subaccount's ID.
The order and position are owned by the isolated subaccount (user_id, for
example 123456), not the main account. Responses also carry main_uid,
which identifies the owning main account.
Cross and isolated positions can coexist on the same instrument. A main account
can maintain a cross position while simultaneously holding an isolated position on
the same instrument via a provisioned slot. Each position is margined, tracked,
and managed independently under its respective account ID (user_id).

## 1.2 Two flags: routing versus visibility

Because isolated records live on subaccounts, most operations take one of two
flags. Mixing them up is the most common integration mistake.
\* isolated: true routes a single-order operation (place, edit, cancel,
close, leverage, per-order reads) to the subaccount that owns the instrument
or order. The default is false, so omitting it silently targets cross
margin instead of producing an error.
\* include_isolated: true widens a main-account list, snapshot, or mass
cancel to include hidden isolated subaccounts. Without it, hidden isolated
slots are excluded.
\* subaccount_id targets one discovered subaccount directly. History calls
for a slot require subaccount_id; they do not aggregate with include_isolated.
| Operation | Methods | Flag | If omitted |
| - | - | - | - |
