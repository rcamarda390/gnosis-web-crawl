---
title: "3commas-api rest-api--get-strategies-history"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/get-strategies-history
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--get-strategies-history."
relates_to:
---

# 3commas-api rest-api--get-strategies-history

> Source: https://trade.3commas.io/docs/rest-api/get-strategies-history · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--get-strategies-history.

Permissions: strategy:read

Weight: 30

```
GET

## https://trade.3commas.io/open_api/strategies/history
```

Returns historical trading strategies limited to the most recent 3 months of stored data.
*Cabinet Positions page strategies*
*Sorted by updatedAt datetime in DESC order*

Warning

Recently finished strategies are moved to history after at least 2 minutes.
If a recently completed, canceled, or otherwise finished strategy is missing from history, please wait a few minutes and try again.

Warning

Strategies opened manually through the Terminal are not accessible via the Open API.

## Request

### Query Parameters

page integer

Possible values: >= 1

Page number.

Example: 2

limit integer

Possible values: >= 1 and <= 100

Max number of returned items per page.

Example: 2

exchanges string

Filter by exchanges codes. (Provide only unique and supported by platform exchanges codes separated by comma with no spaces)

Example: BINANCE,BINANCE_DELIVERY,OKEX,BYBIT

apiProfiles string

Filter by API profiles codes. (Provide only unique API profiles codes separated by comma with no spaces)

Example: 1234abcde,traj52AAkwe,83hdsmn327

statuses string

Possible values: [completed, canceled, panic_exited, unlinked, failed]

Filter by statuses.

Example: completed,canceled,panic_exited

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

Returns trading strategies data.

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
  url: 'https://trade.3commas.io/open_api/strategies/history',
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
