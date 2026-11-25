---
title: "Advanced Trade WebSocket Overview: Websocket Code Samples"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/websocket/websocket-overview
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Advanced Trade WebSocket Overview: Websocket Code Samples."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-overview.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-overview-3.md
---

# Advanced Trade WebSocket Overview

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/websocket/websocket-overview · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Advanced Trade WebSocket Overview: Websocket Code Samples.

## Websocket Code Samples

Use the code samples to subscribe to one or more Advanced Trade WebSocket channels using CDP API Keys.
> [tab] JavaScript
>
> ```javascript lines wrap theme={null}
> // JS Example for subscribing to a channel
> /\* eslint-disable \*/
> const WebSocket = require("ws");
> const { sign } = require("jsonwebtoken");
> const crypto = require("crypto");
> const fs = require("fs");
>
> // Derived from your Coinbase CDP API Key
> // SIGNING_KEY: the signing key provided as a part of your API key. Also called the "SECRET KEY"
> // API_KEY: the api key provided as a part of your API key. also called the "API KEY NAME"
> const API_KEY = "organizations/{org_id}/apiKeys/{key_id}";
> const SIGNING_KEY =
> "-----BEGIN EC PRIVATE KEY-----\nYOUR PRIVATE KEY\n-----END EC PRIVATE KEY-----\n";
>
> const algorithm = "ES256";
>
> if (!SIGNING_KEY.length || !API_KEY.length) {
> throw new Error("missing mandatory environment variable(s)");
> }
>
> const CHANNEL_NAMES = {
> level2: "level2",
> user: "user",
> tickers: "ticker",
> ticker_batch: "ticker_batch",
> status: "status",
> market_trades: "market_trades",
> candles: "candles",
> };
>
> // The base URL of the API
> const WS_API_URL = "wss://advanced-trade-ws.coinbase.com";
>
> function signWithJWT(message, channel, products = []) {
> const jwt = sign(
> {
> iss: "cdp",
> nbf: Math.floor(Date.now() / 1000),
> exp: Math.floor(Date.now() / 1000) + 120,
> sub: API_KEY,
> },
> SIGNING_KEY,
> {
> algorithm,
> header: {
> kid: API_KEY,
> nonce: crypto.randomBytes(16).toString("hex"),
> },
> }
> );
>
> return { ...message, jwt: jwt };
> }
>
> const ws = new WebSocket(WS_API_URL);
>
> function subscribeToProducts(products, channelName, ws) {
> const message = {
> type: "subscribe",
> channel: channelName,
> product_ids: products,
> };
> const subscribeMsg = signWithJWT(message, channelName, products);
> ws.send(JSON.stringify(subscribeMsg));
> }
>
> function unsubscribeToProducts(products, channelName, ws) {
> const message = {

## Websocket Code Samples (cont. 1)

> type: "unsubscribe",
> channel: channelName,
> product_ids: products,
> };
> const subscribeMsg = signWithJWT(message, channelName, products);
> ws.send(JSON.stringify(subscribeMsg));
> }
>
> function onMessage(data) {
> const parsedData = JSON.parse(data);
> fs.appendFile("Output1.txt", data, (err) => {
> // In case of a error throw err.
> if (err) throw err;
> });
> }
>
> const connections = [];
> let sentUnsub = false;
> for (let i = 0; i < 1; i++) {
> const date1 = new Date(new Date().toUTCString());
> const ws = new WebSocket(WS_API_URL);
>
> ws.on("message", function (data) {
> const date2 = new Date(new Date().toUTCString());
> const diffTime = Math.abs(date2 - date1);
> if (diffTime > 5000 && !sentUnsub) {
> unsubscribeToProducts(["BTC-USD"], CHANNEL_NAMES.level2, ws);
> sentUnsub = true;
> }
>
> const parsedData = JSON.parse(data);
> fs.appendFile("Output1.txt", data, (err) => {
> // In case of a error throw err.
> if (err) throw err;
> });
> });
>
> ws.on("open", function () {
> const products = ["BTC-USD"];
> subscribeToProducts(products, CHANNEL_NAMES.level2, ws);
> });
>
> connections.push(ws);
> }
> ```
> [tab] Python
>
> ```python lines wrap theme={null}
> # Python Example for subscribing to a channel
> import time
> import json
> import jwt
> import hashlib
> import os
> import websocket
> import threading
> from datetime import datetime, timedelta
>
> # Derived from your Coinbase CDP API Key
> # SIGNING_KEY: the signing key provided as a part of your API key. Also called the "SECRET KEY"
> # API_KEY: the api key provided as a part of your API key. also called the "API KEY NAME"
> API_KEY = "organizations/{org_id}/apiKeys/{key_id}"
> SIGNING_KEY = """-----BEGIN EC PRIVATE KEY-----
> YOUR PRIVATE KEY
> -----END EC PRIVATE KEY-----"""
>
> ALGORITHM = "ES256"
>
> if not SIGNING_KEY or not API_KEY:
> raise ValueError("Missing mandatory environment variable(s)")
>
> CHANNEL_NAMES = {
> "level2": "level2",
> "user": "user",
> "tickers": "ticker",
