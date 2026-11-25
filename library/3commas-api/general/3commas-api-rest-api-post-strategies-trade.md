---
title: "3commas-api rest-api--post-strategies-trade"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/post-strategies-trade
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--post-strategies-trade."
relates_to:
---

# 3commas-api rest-api--post-strategies-trade

> Source: https://trade.3commas.io/docs/rest-api/post-strategies-trade · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--post-strategies-trade.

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

## 3commas-api rest-api--post-strategies-trade (continued 1)

```
const axios = require('axios');
let data = JSON.stringify({
  "clientId": "mega-omega~client-id-1773735061000",
  "exchangeCode": "BINANCE",
  "pairCode": "ETHUSDT",
  "profiles": [
    {
      "code": "my-profile-code",
      "multiplier": 1
    }
  ],
  "side": "long",
  "orderType": "limit",
  "orderTypeSettings": null,
  "takeProfitOrderType": "market",
  "stopLossOrderType": "market",
  "price": 1234.56,
  "timeToLive": 60,
  "amountPerTrade": 100,
  "amountPerTradeType": "base",
  "leverage": 1,
  "extraOrderCount": 3,
  "extraOrderDeviation": 0.002,
  "extraOrderVolumeMultiplier": 1.25,
  "extraOrderDeviationMultiplier": 1.15,
  "extraOrderCostAveraging": "base",
  "applyDcaForFirstSafetyOrder": false,
  "takeProfits": [
    {
      "portfolio": 0.5,
      "priceDeviation": 0.001,
      "price": null
    },
    {
      "portfolio": 0.5,
      "priceDeviation": 0.3,
      "price": null
    }
  ],
  "takeProfitBaseOn": "average_price",
  "stopLoss": 0.05,
  "stopLossPrice": 123.21,
  "stopLossBaseOn": "entry_order",
  "stopLossMove": 0.01,
  "stopLossMoveExecute": -0.005,
  "trailingStopActivation": 0.02,
  "trailingStopExecute": 0.01,
  "reduceOnly": true,
  "keepPositionOpen": true,
  "placeConditionalOrdersOnExchange": false
});

let config = {
  method: 'post',
  maxBodyLength: Infinity,
  url: 'https://trade.3commas.io/open_api/strategies/trade',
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
