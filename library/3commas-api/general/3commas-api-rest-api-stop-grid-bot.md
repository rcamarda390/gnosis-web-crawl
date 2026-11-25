---
title: "3commas-api rest-api--stop-grid-bot"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/stop-grid-bot
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--stop-grid-bot."
relates_to:
---

# 3commas-api rest-api--stop-grid-bot

> Source: https://trade.3commas.io/docs/rest-api/stop-grid-bot · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--stop-grid-bot.

Permissions: grid\_bot:write

Weight: 2

```
POST

## https://trade.3commas.io/open_api/grid_bots/:code/stop
```

Stop a running Grid Bot through the cabinet action. stop\_only keeps positions open; stop\_and\_close\_all requests closing them; stop\_and\_close\_all\_and\_convert\_to\_profit\_currency also converts proceeds and is spot only. For webhook bots, awaitStartSignal true moves to waiting for a new start alert; false stops fully. The cabinet form defaults to true for webhook bots, but this API defaults to false if omitted. No 2FA code is needed, even when Trading 2FA is on.

## Request

### Path Parameters

code stringrequired

Grid Bot code returned by create or findMany.

### Header Parameters

X-Recv-Window string

How long in milliseconds the request remains valid. (Value range: [1; 60000]; Default: 10000)

Example: 20000

* application/json

### Bodyrequired

stopConditionstringrequired

Possible values: [stop_only, stop_and_close_all, stop_and_close_all_and_convert_to_profit_currency]

awaitStartSignalboolean

Webhook bots only: true waits for a new start alert after stopping.

## Responses

* 200
* 401
* 405
* 429
* 500

Stop a running Grid Bot through the cabinet action. stop\_only keeps positions open; stop\_and\_close\_all requests closing them; stop\_and\_close\_all\_and\_convert\_to\_profit\_currency also converts proceeds and is spot only. For webhook bots, awaitStartSignal true moves to waiting for a new start alert; false stops fully. The cabinet form defaults to true for webhook bots, but this API defaults to false if omitted. No 2FA code is needed, even when Trading 2FA is on.

* application/json

* Schema
* Example (auto)

Schema

stoppedboolean

True after stop.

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
  "stopCondition": "stop_only",
  "awaitStartSignal": true
});

let config = {
  method: 'post',
  maxBodyLength: Infinity,
  url: 'https://trade.3commas.io/open_api/grid_bots/:code/stop',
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
