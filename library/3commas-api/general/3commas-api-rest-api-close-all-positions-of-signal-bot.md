---
title: "3commas-api rest-api--close-all-positions-of-signal-bot"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/close-all-positions-of-signal-bot
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--close-all-positions-of-signal-bot."
relates_to:
---

# 3commas-api rest-api--close-all-positions-of-signal-bot

> Source: https://trade.3commas.io/docs/rest-api/close-all-positions-of-signal-bot · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--close-all-positions-of-signal-bot.

Permissions: signal\_bot:write

Weight: 2

```
POST

## https://trade.3commas.io/open_api/signal_bots/:code/close-all
```

Request closing all open positions of this Signal Bot using the cabinet action. The bot itself stays in its current state and may open positions again. The response acknowledges the request, not completed exchange fills.

## Request

### Path Parameters

code stringrequired

Signal Bot code returned by create or findMany.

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

Request closing all open positions of this Signal Bot using the cabinet action. The bot itself stays in its current state and may open positions again. The response acknowledges the request, not completed exchange fills.

* application/json

* Schema
* Example (auto)

Schema

stringstring

Possible values: [ok]

Example: ok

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
  method: 'post',
  maxBodyLength: Infinity,
  url: 'https://trade.3commas.io/open_api/signal_bots/:code/close-all',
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
