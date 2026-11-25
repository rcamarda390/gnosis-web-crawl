---
title: "3commas-api rest-api--get-signal-logs-of-grid-bot"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/get-signal-logs-of-grid-bot
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--get-signal-logs-of-grid-bot."
relates_to:
---

# 3commas-api rest-api--get-signal-logs-of-grid-bot

> Source: https://trade.3commas.io/docs/rest-api/get-signal-logs-of-grid-bot · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--get-signal-logs-of-grid-bot.

Permissions: grid\_bot:read

Weight: 5

```
GET

## https://trade.3commas.io/open_api/grid_bots/:code/logs
```

List signal logs of this Grid Bot, newest first. Opening logs marks the bot's log notification as seen, as in the cabinet. Available only for webhook Grid Bots; alert logs cover the last three days. Each item includes createdAt, updatedAt, message, comment and status.

## Request

### Path Parameters

code stringrequired

Grid Bot code returned by create or findMany.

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

List signal logs of this Grid Bot, newest first. Opening logs marks the bot's log notification as seen, as in the cabinet. Available only for webhook Grid Bots; alert logs cover the last three days. Each item includes createdAt, updatedAt, message, comment and status.

* application/json

* Schema
* Example (auto)

Schema

pagination object

itemsobject[]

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
  url: 'https://trade.3commas.io/open_api/grid_bots/:code/logs',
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
