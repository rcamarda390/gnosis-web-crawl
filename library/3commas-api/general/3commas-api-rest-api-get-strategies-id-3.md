---
title: "3commas-api rest-api--get-strategies-id: Responses (cont. 3)"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/get-strategies-id
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--get-strategies-id: Responses (cont. 3)."
relates_to:
  - by-subject/3commas-api/general/3commas-api-rest-api-get-strategies-id.md
  - by-subject/3commas-api/general/3commas-api-rest-api-get-strategies-id-2.md
---

# 3commas-api rest-api--get-strategies-id

> Source: https://trade.3commas.io/docs/rest-api/get-strategies-id · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--get-strategies-id: Responses (cont. 3).

## Responses (cont. 3)

Exit trigger emitter.

Example: panic_exit

takeProfits object[]

takeProfitBaseOnstring

Take profits price averaging condition.

Possible values: [entry_order, average_price]

Default value: average_price

stopLossnumber | nullnullable

Initial calculated stop-loss price in the pair's quote currency. This may remain null when a stop loss is added later by editing the strategy; use updatedStopLoss for the current trigger price.

Example: 0.25992

updatedStopLossnumber | nullnullable

Current stop-loss trigger price in the pair's quote currency, including later edits and break-even moves. Use this field to display the active stop loss.

Example: 0.25992

stopLossStatusstring

Stop loss trigger state.

Possible values: [not triggered, triggered, completed]

Example: not triggered

stopLossBaseOnstring

Stop loss price averaging condition.

Possible values: [entry_order, average_price]

Default value: entry_order

stopLossMove objectnullable

trailingStopActivationnumber | nullnullable

Activation price deviation. In hundredth percentage. Range: (0; 1] -> from 0% to 100%.

Possible values: > 0

Example: 0.02

trailingStopExecutenumber | nullnullable

Execute price deviation. In hundredth percentage. Range: (0; 1] -> from 0% to 100%.

Possible values: > 0

Example: 0.01

reduceOnlyboolean

Reduce only for exits. No effect for spot strategies.

Default value: true

keepPositionOpenboolean

Keep my position open. Effects only spot strategies without exit conditions.

Default value: true

placeConditionalOrdersOnExchangeboolean

Exit conditional orders are placed directly on the exchange.
Supported on BYBIT-SWAP (USDT-M) and BINANCE-FUTURES (USDT-M).
Ignored for DCA and for best_bid_ask_limit exits.

Default value: false

paperTradingboolean

Demo trading or not.

Example: true

createdBystring

From which tool or entrypoint strategy was created.

Possible values: [open_api, terminal, signal_bot, signal_provider_channel]

Example: open_api

timeToLivenumber | nullnullable

## Responses (cont. 4)

Limit order time in force value in minutes.

Example: null

precision objectnullable

highestReachedPrice objectnullable

lowestReachedPrice objectnullable

exitTrigger objectnullable

entryTrigger objectnullable

creationTrigger objectnullable

trader object

signalBot objectnullable

profileStrategies object[]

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
  url: 'https://trade.3commas.io/open_api/strategies/:id',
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
