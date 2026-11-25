---
title: "3commas-api rest-api--post-strategies-id-scale"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/post-strategies-id-scale
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--post-strategies-id-scale."
relates_to:
---

# 3commas-api rest-api--post-strategies-id-scale

> Source: https://trade.3commas.io/docs/rest-api/post-strategies-id-scale · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--post-strategies-id-scale.

Permissions: strategy:write

Weight: 2

```
POST

## https://trade.3commas.io/open_api/strategies/:id/scale
```

Scale a strategy position in or out using the same validation and execution flow as the cabinet form. Acceptance queues the action; it does not mean the order filled.

## Request

### Path Parameters

id stringrequired

Strategy id or clientId.

Examples:

+ Example 1
+ Example 2

Example: 69b90c95d669b08f54756bd1

### Header Parameters

X-Recv-Window string

How long in milliseconds the request remains valid. (Value range: [1; 60000]; Default: 10000)

Example: 20000

* application/json

### Bodyrequired

amountPerTradenumberrequired

Amount to add or remove in the selected unit; for percents, 0.1 means 10%.

Possible values: >= 0

amountPerTradeTypestringrequired

Unit for the amount; available units depend on the strategy and exchange. Use base for BTC and quote for USDT in BTC/USDT; Open API converts these to cabinet units.

orderTypestringrequired

Market or conditional limit order.

Possible values: [market, best_bid_ask_limit]

actionstringrequired

scale\_in adds to each eligible position. After a fill, average-price-based TP/SL and related thresholds recalculate; DCA configuration stays in place. scale\_out partially reduces a position without clearing its TP/SL/DCA settings; a full exit cancels remaining entry, DCA and conditional exit orders. Existing exchange-side conditional orders are not explicitly rebuilt after scale\_in or a partial scale\_out, so verify their exchange prices and quantities. An accepted response only queues the action.

Possible values: [scale_in, scale_out]

orderTypeSettings object

## Responses

* 200
* 401
* 404
* 405
* 429
* 500

Scale action accepted.

* application/json

* Schema
* Example (auto)

Schema

objectobject

Example: {"result":{"status":"success"}}

#### Authorization: X-API-Key

```
name: X-API-Keytype: apiKeyin: headerdescription: HMAC authentication API Keyexample: your_api_key
```

```
name: X-Signaturetype: apiKeyin: headerdescription: HMAC authentication Secret Keyexample: your_secret_key
```

```
name: X-Timestamptype: apiKeyin: headerdescription: HMAC authentication UNIX Timestamp in millisecondsexample: unix_timestamp_in_milliseconds
```

* nodejs
* php
* rust
* python

* AXIOS
* NATIVE
* REQUEST
* UNIREST

```
const axios = require('axios');
let data = JSON.stringify({
  "amountPerTrade": 0.1,
  "amountPerTradeType": "percents",
  "orderType": "market",
  "action": "scale_in"
});

let config = {
  method: 'post',
  maxBodyLength: Infinity,
  url: 'https://trade.3commas.io/open_api/strategies/:id/scale',
  headers: {
    'Content-Type': 'application/json',
    'Accept': 'application/json',
    'X-API-Key': '<X-API-Key>',
    'X-Signature': '<X-Signature>',
    'X-Timestamp': '<X-Timestamp>'
  },
  data : data
};

axios.request(config)
.then((response) => {
  console.log(JSON.stringify(response.data));
})
.catch((error) => {
  console.log(error);
});
```

ResponseClear

Click the <code>Send API Request</code> button above and see the response here!
