---
title: "3commas-api rest-api--stop-signal-bot"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/stop-signal-bot
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--stop-signal-bot."
relates_to:
---

# 3commas-api rest-api--stop-signal-bot

> Source: https://trade.3commas.io/docs/rest-api/stop-signal-bot · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--stop-signal-bot.

Permissions: signal\_bot:write

Weight: 2

```
POST

## https://trade.3commas.io/open_api/signal_bots/:code/stop
```

Stop or pause a Signal Bot using the same action as the cabinet. A disabled bot cannot be stopped again; a bot already in exit-only mode can be disabled but cannot be paused again. The response reports the bot state; closing positions is requested asynchronously and is not confirmed by this response.

## Request

### Path Parameters

code stringrequired

Signal Bot code returned by create or findMany.

### Header Parameters

X-Recv-Window string

How long in milliseconds the request remains valid. (Value range: [1; 60000]; Default: 10000)

Example: 20000

* application/json

### Bodyrequired

stopConditionstringrequired

disable stops receiving new signals; exit\_only pauses entries but continues processing exit signals. exit\_only cannot be combined with closeAll: true.

Possible values: [disable, exit_only]

closeAllbooleanrequired

With disable, true requests closing all open positions; false leaves them open. Must be false with exit\_only.

## Responses

* 200
* 401
* 405
* 429
* 500

Bot stopped or paused.

* application/json

* Schema
* Example (auto)

Schema

resultstring

Possible values: [disabled, exit_only]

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
  "stopCondition": "disable",
  "closeAll": true
});

let config = {
  method: 'post',
  maxBodyLength: Infinity,
  url: 'https://trade.3commas.io/open_api/signal_bots/:code/stop',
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
