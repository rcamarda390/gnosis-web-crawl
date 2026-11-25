---
title: "3commas-api rest-api--get-grid-bot-alerts"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/get-grid-bot-alerts
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--get-grid-bot-alerts."
relates_to:
---

# 3commas-api rest-api--get-grid-bot-alerts

> Source: https://trade.3commas.io/docs/rest-api/get-grid-bot-alerts · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--get-grid-bot-alerts.

Permissions: grid\_bot:read

Weight: 2

```
GET

## https://trade.3commas.io/open_api/grid_bots/:code/alerts
```

Get the webhook URL and start/stop JSON bodies shown by the cabinet Alerts panel. Available for webhook Grid Bots only. POST startExample or stopExample as application/json to webhookUrl (an external signal service, not an Open API route). For example, POST https://wtalerts.com/grid\_bot\_alert/trading\_view with JSON body {"code":"START\_GRID-BOT\_BINANCE\_BTC/USDT\_example-code","startCondition":"immediate"}. Choose stopCondition and awaitStartSignal in the stop body. The webhook accepts the signal asynchronously; check logs and live positions for the outcome.

## Request

### Path Parameters

code stringrequired

Grid Bot code returned by create or findMany.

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

Webhook URL and bot-specific alert templates.

* application/json

* Schema
* Example (auto)

Schema

webhookUrlstring<uri>required

POST JSON alerts to this external URL.

startExample objectrequired

stopExample objectrequired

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
  url: 'https://trade.3commas.io/open_api/grid_bots/:code/alerts',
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
