---
title: "3commas-api rest-api--get-markets"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/get-markets
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--get-markets."
relates_to:
---

# 3commas-api rest-api--get-markets

> Source: https://trade.3commas.io/docs/rest-api/get-markets · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--get-markets.

Permissions: None

Weight: 10+

Description: Weight depends on requested exchanges count.

Examples:

| Weight | Description |
| --- | --- |
| 10 | Requesting for one exchange. |
| 30 | Requesting for three exchanges. |

```
GET

## https://trade.3commas.io/open_api/markets
```

Get exchanges markets

## Request

### Query Parameters

exchanges string

Unique exchanges codes separated by comma. If not provided, then returns all exchanges markets.

Example: BINANCE,OKEX,MEXC,HYPERLIQUID_SWAP

### Header Parameters

X-Recv-Window string

How long in milliseconds the request remains valid. (Value range: [1; 60000]; Default: 10000)

Example: 20000

## Responses

* 200
* 401
* 405
* 429
* 500

Requested exchanges active markets.

Response Headers

* application/json

* Schema
* Example (auto)

Schema

property name\* object[]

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

let config = {
  method: 'get',
  maxBodyLength: Infinity,
  url: 'https://trade.3commas.io/open_api/markets',
  headers: {
    'Accept': 'application/json',
    'X-API-Key': '<X-API-Key>',
    'X-Signature': '<X-Signature>',
    'X-Timestamp': '<X-Timestamp>'
  }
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
