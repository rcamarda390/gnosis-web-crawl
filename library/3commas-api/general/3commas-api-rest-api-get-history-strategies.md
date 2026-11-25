---
title: "3commas-api rest-api--get-history-strategies"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/get-history-strategies
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--get-history-strategies."
relates_to:
---

# 3commas-api rest-api--get-history-strategies

> Source: https://trade.3commas.io/docs/rest-api/get-history-strategies · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--get-history-strategies.

Permissions: strategy:read

Weight: 1

```
GET

## https://trade.3commas.io/open_api/strategies/history/orders/:profileStrategyId
```

Returns historical trading orders related with profileStrategyId.

## Request

### Path Parameters

profileStrategyId stringrequired

ProfileStrategy profileStrategyId.

Example: 69427bcc690d5f842315543d

### Query Parameters

page integer

Possible values: >= 1

Page number.

Example: 2

limit integer

Possible values: >= 1 and <= 100

Max number of returned items per page.

Example: 2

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

Returns history orders data.

Response Headers

* application/json

* Schema
* Example (auto)

Schema

pagination object

items object[]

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
  url: 'https://trade.3commas.io/open_api/strategies/history/orders/:profileStrategyId',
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
