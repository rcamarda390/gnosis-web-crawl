---
title: "Global Derivatives Overview"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/overview
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Global Derivatives Overview."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-overview-2.md
---

# Global Derivatives Overview

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/guides/derivatives/overview · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Global Derivatives Overview.

> Guide to trading Global Derivatives on Advanced Trade
Coinbase International Exchange and Deribit have come together as a unified derivatives platform. On October 1, 2026, Advanced Trade moved international derivatives from INTX onto a Deribit-powered gateway running on the Starbase platform, and INTX perpetuals trading through the Advanced Trade API ended.

## Who is this guide for:

\* These guides are for new or existing Coinbase retail clients and partners who trade Global Derivatives, including anyone moving an INTX integration to the new gateway.
\* Existing Deribit clients can continue to use Deribit services and APIs as they do today.

## What's new for you:

\* 125+ perpetual contracts: Including equity and commodity perpetuals
\* Up to 50x maximum leverage
\* Deeper liquidity: Unified order books from a combined global user base
\* Starbase platform: Faster, more scalable, lower-latency execution
\* Options and dated futures are not yet available through the gateway

## What's changing

\* \*\*New API endpoints.\*\* Derivatives trading runs on a Deribit-powered gateway. The protocol is JSON-RPC 2.0 over HTTP or WebSocket, not REST. Hosts are on the [API reference overview](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-api-reference-advanced-trade-api-rest-api-introduction.md); protocol detail is in the [Technical Guide](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-technical.md).
\* \*\*New products.\*\* 125+ perpetual contracts, including equity and commodity perpetuals, with up to 50x maximum leverage.
\* \*\*A richer trading surface.\*\* New native order types and features are available, including trailing stops, market-limit orders, iceberg orders, and WebSocket order entry.
\* \*\*More order controls.\*\* Choose your margin model per portfolio, trigger stop and take orders on the index, mark, or last price, and auto-cancel resting orders if your WebSocket connection drops (Cancel on Disconnect).

## What's not changing

\* \*\*Your API key.\*\* Keep your existing CDP API key. There are no new credentials to create, and the same key authenticates to the new gateway.
\* \*\*Spot trading.\*\* Spot API endpoints are unaffected and remain on api.coinbase.com.
\* \*\*Funding.\*\* You fund your derivatives account through Coinbase, as today — see Funding below.
\* \*\*Key management.\*\* API keys are still created and managed in the CDP Portal, as today.
This is a different protocol and order model. Some behaviours change — see Order types below. Plan integration time accordingly.

## Migration Guides

The migration is covered in the 4 guides:
> [card] Overview
>
> This guide covers what changed from INTX: products, order types, margin models, and the migration checklist.
> [card] [Technical Guide](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-technical.md)
>
> The implementation reference: authentication, endpoint and schema mapping, and spec references.
> [card] [Deribit Partners Guide](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-deribit-partners.md)
>
> For registered Deribit partners — how the Coinbase integration affects an existing Deribit integration.
> [card] [INTX Partners Guide](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-guides-derivatives-intx-partners.md)
>
> For partners on Coinbase's international (INTX) platform moving to the new Deribit-backed service.
