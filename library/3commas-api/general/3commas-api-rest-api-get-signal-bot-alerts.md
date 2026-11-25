---
title: "3commas-api rest-api--get-signal-bot-alerts"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/get-signal-bot-alerts
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--get-signal-bot-alerts."
relates_to:
---

# 3commas-api rest-api--get-signal-bot-alerts

> Source: https://trade.3commas.io/docs/rest-api/get-signal-bot-alerts · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--get-signal-bot-alerts.

Permissions: signal\_bot:read

Weight: 2

```
GET

## https://trade.3commas.io/open_api/signal_bots/:code/alerts
```

Get the same webhook URL and action codes as the cabinet Alerts panel, plus JSON body templates for this bot. POST to webhookUrl, an external signal service rather than an Open API route. For message mode (shown by the cabinet for trading\_view), POST an alerts[pair].codes.enterLong value as a text/plain body. For base\_json and advanced\_json, POST alerts[pair].entryExample or exitExample as application/json, replacing code with another returned action code for a different side or exit. trading\_view\_strategy uses strategyTemplate with TradingView placeholders resolved and advanced\_json; it is unavailable for multiple-pair bots. take\_profit\_com and runbot providers use the same source-specific URL, while custom and other may send JSON directly; the configured bot source must equal the URL source. custom requires an approved sending IP. For example, POST https://wtalerts.com/bot/trading\_view with text/plain body ENTER-LONG\_BINANCE\_BTCUSDT\_MY-BOT\_5M\_example-code. The webhook accepts signals asynchronously; HTTP success does not confirm an opened position. Check signal logs and live positions.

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

Webhook URL and bot-specific alert templates.

* application/json

* Schema
* Example (auto)

Schema

webhookUrlstring<uri>required

POST signals to this external URL.

signalSourcestringrequired

Source configured on the bot; included in webhookUrl.

alertSettingsTypestringrequired

Determines whether to send plain text, JSON with basic fields or JSON with advanced settings.

Possible values: [message, base_json, advanced_json]

alerts objectrequired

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
  url: 'https://trade.3commas.io/open_api/signal_bots/:code/alerts',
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
