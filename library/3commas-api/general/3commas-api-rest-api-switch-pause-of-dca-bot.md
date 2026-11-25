---
title: "3commas-api rest-api--switch-pause-of-dca-bot"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/switch-pause-of-dca-bot
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--switch-pause-of-dca-bot."
relates_to:
---

# 3commas-api rest-api--switch-pause-of-dca-bot

> Source: https://trade.3commas.io/docs/rest-api/switch-pause-of-dca-bot · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--switch-pause-of-dca-bot.

Permissions: dca\_bot:write

Weight: 2

```
POST

## https://trade.3commas.io/open_api/dca_bots/:code/switch-pause
```

Switching pause stops an active DCA Bot or starts a fully paused one. Bots in paused\_with\_unrealized state cannot use this cabinet action. Check current status before calling. When pausing, stopCondition is required. stop\_only leaves positions open; stop\_and\_close\_all requests closing them. When starting, omit stopCondition. Starting resumes automated trading and runs the cabinet subscription checks. No 2FA code is needed, even when Trading 2FA is on.

## Request

### Path Parameters

code stringrequired

DCABot code returned by findMany.

### Header Parameters

X-Recv-Window string

How long in milliseconds the request remains valid. (Value range: [1; 60000]; Default: 10000)

Example: 20000

* application/json

### Body

stopConditionstring

Required when pausing; omit when resuming.

Possible values: [stop_only, stop_and_close_all]

## Responses

* 200
* 401
* 405
* 429
* 500

Switching pause stops an active DCA Bot or starts a fully paused one. Bots in paused\_with\_unrealized state cannot use this cabinet action. Check current status before calling. When pausing, stopCondition is required. stop\_only leaves positions open; stop\_and\_close\_all requests closing them. When starting, omit stopCondition. Starting resumes automated trading and runs the cabinet subscription checks. No 2FA code is needed, even when Trading 2FA is on.

* application/json

* Schema
* Example (auto)

Schema

pausedboolean

True after pause; false after start.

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
  "stopCondition": "stop_only"
});

let config = {
  method: 'post',
  maxBodyLength: Infinity,
  url: 'https://trade.3commas.io/open_api/dca_bots/:code/switch-pause',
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
