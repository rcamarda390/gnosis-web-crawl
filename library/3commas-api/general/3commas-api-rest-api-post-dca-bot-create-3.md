---
title: "3commas-api rest-api--post-dca-bot-create: Responses"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/post-dca-bot-create
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--post-dca-bot-create: Responses."
relates_to:
  - by-subject/3commas-api/general/3commas-api-rest-api-post-dca-bot-create.md
  - by-subject/3commas-api/general/3commas-api-rest-api-post-dca-bot-create-2.md
---

# 3commas-api rest-api--post-dca-bot-create

> Source: https://trade.3commas.io/docs/rest-api/post-dca-bot-create · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--post-dca-bot-create: Responses.

## Responses

* 200
* 401
* 405
* 429
* 500

DCABot saved through the cabinet upsert flow. The response repeats the submitted payload and does not include the generated bot code; use findMany to obtain it.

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

```
const axios = require('axios');
let data = JSON.stringify({
  "name": "My DCA Bot",
  "exchangeCode": "BINANCE",
  "pairsCodes": [
    "BTCUSDT"
  ],
  "profilesCodes": [
    "my-profile-code"
  ],
  "dcaTradingType": "long",
  "amountPerTrade": 20,
  "amountPerTradeType": "quote",
  "orderType": "market",
  "entrySignalCondition": "immediate",
  "applyDcaForFirstSafetyOrder": false,
  "extraOrderCount": 20,
  "extraOrderDeviation": 0.008,
  "extraOrderVolumeMultiplier": 1,
  "extraOrderDeviationMultiplier": 1.2,
  "extraOrderCostAveraging": "base",
  "takeProfits": [
    {
      "priceDeviation": 0.02,
      "portfolio": 1
    }
  ],
  "leverage": 1,
  "advancedIndicators": false
});

let config = {
  method: 'post',
  maxBodyLength: Infinity,
  url: 'https://trade.3commas.io/open_api/dca_bots/create',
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

## Responses (cont. 1)

Click the <code>Send API Request</code> button above and see the response here!
