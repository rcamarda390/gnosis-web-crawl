---
title: "3commas-api rest-api--post-signal-bot-create: Bodyrequired (cont. 3)"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/post-signal-bot-create
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--post-signal-bot-create: Bodyrequired (cont. 3)."
relates_to:
  - by-subject/3commas-api/general/3commas-api-rest-api-post-signal-bot-create.md
  - by-subject/3commas-api/general/3commas-api-rest-api-post-signal-bot-create-2.md
---

# 3commas-api rest-api--post-signal-bot-create

> Source: https://trade.3commas.io/docs/rest-api/post-signal-bot-create · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--post-signal-bot-create: Bodyrequired (cont. 3).

## Bodyrequired (cont. 3)

extraOrderCostAveragingstring | nullnullable

Conventional asset used as the amount reference: base keeps the traded-asset quantity (BTC in BTC/USDT); quote keeps its cost (USDT). Exchange rules round final orders.

Possible values: [base, quote, null]

extraOrderTypestring | nullnullable

market waits until price crosses the calculated level, then submits at the current price; limit places a resting order at that level, including the first extra order immediately after entry.

Possible values: [market, limit, null]

applyDcaForFirstSafetyOrderboolean

UI DCA mode: true = Order Averaging, applying size and spacing multipliers to the first extra order; false = Position Averaging, starting that order with the initial size and unmultiplied spacing.

Default value: false

## Responses

* 200
* 401
* 405
* 429
* 500

Signal Bot saved using the cabinet upsert flow.

* application/json

* Schema
* Example (auto)

Schema

result object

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

## Responses (cont. 1)

```
const axios = require('axios');
let data = JSON.stringify({
  "name": "My Signal Bot",
  "about": "string",
  "time": "5M",
  "exchanges": {},
  "multipleEntries": true,
  "dynamicPair": true,
  "swingTrade": true,
  "maxOpenPositions": 0,
  "alertSettingsType": "message",
  "signalSource": "trading_view",
  "maxCapitalUsdCents": 0,
  "amountPerTrade": 0,
  "amountPerTradeType": "base",
  "orderType": "market",
  "orderTypeSettings": "Unknown Type: object,null",
  "limitOrderPriceType": "bid",
  "limitOrderPriceDeviation": 0,
  "limitOrderPriceDeviationType": "quote",
  "timeToLive": 0,
  "takeProfits": [
    {
      "price": 0,
      "priceDeviation": 0,
      "portfolio": 0
    }
  ],
  "takeProfitBaseOn": "average_price",
  "takeProfitOrderType": "market",
  "takeProfitOrderTypeSettings": "Unknown Type: object,null",
  "stopLoss": 0,
  "stopLossBaseOn": "entry_order",
  "stopLossOrderType": "market",
  "stopLossOrderTypeSettings": "Unknown Type: object,null",
  "stopLossMove": 0,
  "stopLossMoveExecute": 0,
  "trailingStopActivation": 0,
  "trailingStopExecute": 0,
  "reduceOnly": true,
  "keepPositionOpen": true,
  "placeConditionalOrdersOnExchange": true,
  "extraOrderCount": 0,
  "extraOrderDeviation": 0,
  "extraOrderVolumeMultiplier": 0,
  "extraOrderDeviationMultiplier": 0,
  "extraOrderCostAveraging": "base",
  "extraOrderType": "market",
  "applyDcaForFirstSafetyOrder": false
});

let config = {
  method: 'post',
  maxBodyLength: Infinity,
  url: 'https://trade.3commas.io/open_api/signal_bots/create',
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
