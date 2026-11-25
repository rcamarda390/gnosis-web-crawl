---
title: "3commas-api rest-api--patch-strategies-trade: Responses"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/patch-strategies-trade
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--patch-strategies-trade: Responses."
relates_to:
  - by-subject/3commas-api/general/3commas-api-rest-api-patch-strategies-trade.md
---

# 3commas-api rest-api--patch-strategies-trade

> Source: https://trade.3commas.io/docs/rest-api/patch-strategies-trade · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--patch-strategies-trade: Responses.

## Responses

* 202
* 400
* 401
* 404
* 405
* 429
* 500

Action accepted and triggered.

Response Headers

* application/json

* Schema
* Example (auto)

Schema

objectobject

Example: {"code":202,"result":{"info":"Strategy 'Edit' triggered"}}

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
  "takeProfitOrderType": "market",
  "takeProfits": [
    {
      "portfolio": 0.5,
      "price": 133.33
    },
    {
      "portfolio": 0.5,
      "price": 144.44
    }
  ],
  "takeProfitBaseOn": "entry_order",
  "stopLossOrderType": "market",
  "stopLossPrice": 123.21,
  "stopLossBaseOn": "entry_order",
  "stopLossMovePrice": 125.67,
  "stopLossMoveExecutePrice": 124.5,
  "trailingStopActivation": 0.02,
  "trailingStopExecute": 0.01,
  "reduceOnly": true,
  "placeConditionalOrdersOnExchange": true
});

let config = {
  method: 'patch',
  maxBodyLength: Infinity,
  url: 'https://trade.3commas.io/open_api/strategies/:id/edit',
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
