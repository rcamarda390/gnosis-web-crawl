---
title: "3commas-api rest-api--restart-grid-bot"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/restart-grid-bot
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--restart-grid-bot."
relates_to:
---

# 3commas-api rest-api--restart-grid-bot

> Source: https://trade.3commas.io/docs/rest-api/restart-grid-bot · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--restart-grid-bot.

Permissions: grid\_bot:write

Weight: 2

```
POST

## https://trade.3commas.io/open_api/grid_bots/:code/restart
```

Restart a fully stopped Grid Bot using the cabinet action. Grid Bot AI bots do not offer this action. The bot cannot restart while an API error blocks it. Restart resumes automated trading and can open positions. No 2FA code is needed, even when Trading 2FA is on.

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

Restart a fully stopped Grid Bot using the cabinet action. Grid Bot AI bots do not offer this action. The bot cannot restart while an API error blocks it. Restart resumes automated trading and can open positions. No 2FA code is needed, even when Trading 2FA is on.

* application/json

* Schema
* Example (auto)

Schema

restartedboolean

True after restart.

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
  url: 'https://trade.3commas.io/open_api/grid_bots/:code/restart',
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
