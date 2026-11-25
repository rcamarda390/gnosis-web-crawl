---
title: "3commas-api rest-api--patch-grid-bot-edit"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/patch-grid-bot-edit
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--patch-grid-bot-edit."
relates_to:
---

# 3commas-api rest-api--patch-grid-bot-edit

> Source: https://trade.3commas.io/docs/rest-api/patch-grid-bot-edit · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--patch-grid-bot-edit.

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

## 3commas-api rest-api--patch-grid-bot-edit (continued 1)

```
const axios = require('axios');
let data = JSON.stringify({
  "name": "My Grid Bot",
  "exchangeCode": "BINANCE",
  "pairCode": "BTCUSDT",
  "profilesCodes": [
    "my-profile-code"
  ],
  "gridType": "interval",
  "gridMethod": "classic",
  "gridTradingType": "long",
  "midPrice": 0,
  "highPrice": 0,
  "lowPrice": 0,
  "gridPercentStep": 0,
  "investmentBase": 0,
  "investmentRef": 0,
  "amountPerTrade": 0,
  "amountPerTradeType": "quote",
  "amountPerTradeMultiplier": 0.1,
  "leverage": 0,
  "exchangeLeverage": 0,
  "signalCode": "string",
  "startCondition": "immediate",
  "signalSource": "string",
  "stopCondition": "stop_only",
  "profitCurrencyType": "base",
  "takeProfit": 0,
  "takeProfitOrderType": "market",
  "takeProfitOrderTypeSettings": "Unknown Type: object,null",
  "stopLoss": 0,
  "stopLossPnlCompareType": "total",
  "trailingStopActivation": 0,
  "trailingStopExecute": 0,
  "trailingStopPnlCompareType": "total",
  "strategyProfitCondition": "take_profit",
  "strategyStopLossFixedPercentRatio": 0,
  "stopOnOutOfGrid": false,
  "pumpProtection": false,
  "pumpProtectionOrderType": "market",
  "maxRequiredAmount": "string",
  "indicators": "Unknown Type: object,null"
});

let config = {
  method: 'patch',
  maxBodyLength: Infinity,
  url: 'https://trade.3commas.io/open_api/grid_bots/:code/edit',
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
