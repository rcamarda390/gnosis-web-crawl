---





**Permissions:** strategy:write

**Weight:** 1

```
POST

## https://trade.3commas.io/open_api/strategies/trade
```

Add new trading strategy

## Request

### Header Parameters

**X-Recv-Window** string

How long in milliseconds the request remains valid. (Value range: [1; 60000]; Default: 10000)

**Example:** `20000`

* application/json

### Body**required**

New trade request data.

**clientId**string | nullnullable

Provided by user unique strategy identifier.

**Possible values:** `>= 32 characters` and `<= 64 characters`, Value must match regular expression `^[~=\-a-zA-Z0-9]+$`

**Example:** `mega-omega~client-id-1773735061000`

**exchangeCode**stringrequired

Exchange code.

**Example:** `BINANCE`

**pairCode**stringrequired

Exchange market identifier.

**Example:** `ETHUSDT`

**profiles** object[]required

**profilesCodes**string[]deprecated

Deprecated and rejected. Use profiles with code and optional multiplier.

**Possible values:** `>= 1`

**side**stringrequired

Entry order side.

**Possible values:** [`long`, `short`]

**Example:** `long`

**orderType**stringrequired

Entry order type

**Possible values:** [`market`, `limit`, `best_bid_ask_limit`]

**Example:** `limit`

**orderTypeSettings** objectnullable

**takeProfitOrderType**string

Take Profit order type

**Possible values:** [`market`, `best_bid_ask_limit`]

**Example:** `market`

**stopLossOrderType**string

Stop Loss order type

**Possible values:** [`market`, `best_bid_ask_limit`]

**Example:** `market`

**price**number | nullnullable

Entry order price.

Required for limit order

**Example:** `1234.56`

**timeToLive**number | nullnullable

Limit order time in force value in minutes.

Required for limit order

**Possible values:** `>= 5` and `<= 20160`

**Example:** `60`

**amountPerTrade**numberrequired

Initial entry trade amount value.

**Possible values:** `> 0`

**Example:** `100`

**amountPerTradeType**stringrequired

`contracts` - trade amount provided in contracts. Only for futures/swap markets.  
`percents` - trade amount provided in portfolio percents ratio. Range: (0; 1] -> from 0% to 100%.  
`$` - trade amount provided in $.  
`quote` - trade amount provided in Exchange `quote` currency.  
`base` - trade amount provided in Exchange `base` currency.

**Possible values:** [`quote`, `base`, `$`, `percents`, `contracts`]

**Example:** `base`

**amountPerTradeMultiplier**number | nullnullabledeprecated

Deprecated and rejected. Set multiplier separately for each item in profiles.

**Possible values:** `>= 0.1` and `<= 125`

**leverage**number | nullnullable

Shared leverage reference for all selected API profiles. Does not change the exchange leverage setting.

**Possible values:** `>= 1` and `<= 125`

**Default value:** `1`

**extraOrderCount**integer | nullnullable

Entry order + DCA orders total count.

**Possible values:** `>= 1` and `<= 30`

**Example:** `3`

**extraOrderDeviation**number | nullnullable

DCA order price deviation.

**Possible values:** `>= 0.001` and `<= 0.2`

**Example:** `0.002`

**extraOrderVolumeMultiplier**number | nullnullable

DCA order volume multiplier.

**Possible values:** `>= 0.1` and `<= 10`

**Example:** `1.25`

**extraOrderDeviationMultiplier**number | nullnullable

DCA order price deviation multiplier.

**Possible values:** `>= 0.1` and `<= 10`

**Example:** `1.15`

**extraOrderCostAveraging**string | nullnullable

DCA orders cost averaging.  
`null` ⇒ Based on exchange preferences  
`base` ⇒ Fixed coin amount (Each DCA order buys the same amount of the asset (e.g., 0.01 ETH). Order cost varies with price.).  
`quote` ⇒ Fixed order value (Each DCA order uses the same amount of quote currency (e.g., $20). Coin amount varies with price.).

**Possible values:** [`base`, `quote`, `null`]

**Default value:** `null`

**applyDcaForFirstSafetyOrder**boolean

DCA mode  
`true` ⇒ Order averaging (Apply amount multiplier from first DCA extra order)  
`false` ⇒ Position averaging (First DCA extra order has the same amount as entry order)

**Default value:** `false`

**takeProfits** object[]

**takeProfitBaseOn**string

Take profits price averaging condition.

**Possible values:** [`entry_order`, `average_price`]

**Default value:** `average_price`

**stopLoss**number | nullnullable

Trigger price deviation. In hundredth percentage. Range: (0; 1] -> from 0% to 100%.

**Possible values:** `> 0`

**Example:** `0.05`

**stopLossPrice**number | nullnullable

Trigger strict price.

**Possible values:** `> 0`

**Example:** `123.21`

**stopLossBaseOn**string

Stop loss price averaging condition.

**Possible values:** [`entry_order`, `average_price`]

**Default value:** `entry_order`

**stopLossMove**number | nullnullable

Move to break-even trigger price deviation. In hundredth percentage. Range: (0; 1] -> from 0% to 100%.

**Possible values:** `> 0`

**Example:** `0.01`

**stopLossMoveExecute**number | nullnullable

Move to break-even price deviation. In hundredth percentage. Range: (-1; stopLossMove).

**Example:** `-0.005`

**trailingStopActivation**number | nullnullable

Activation price deviation. In hundredth percentage. Range: (0; 1] -> from 0% to 100%.

**Possible values:** `> 0`

**Example:** `0.02`

**trailingStopExecute**number | nullnullable

Execute price deviation. In hundredth percentage. Range: (0; 1] -> from 0% to 100%.

**Possible values:** `> 0`

**Example:** `0.01`

**reduceOnly**boolean

Reduce only for exits. No effect for spot strategies.

**Default value:** `true`

**keepPositionOpen**boolean

Keep my position open. Effects only spot strategies without exit conditions.

**Default value:** `true`

**placeConditionalOrdersOnExchange**boolean

Exit conditional orders are placed directly on the exchange.  
Supported on BYBIT-SWAP (USDT-M) and BINANCE-FUTURES (USDT-M).  
Ignored for DCA and for `best_bid_ask_limit` exits.

**Default value:** `false`

## Responses

* 200
* 400
* 401
* 405
* 429
* 500

New trade successfully created.

**Response Headers**

* application/json

* Schema
* Example (auto)

**Schema**

**result** object

  
  


---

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
  "clientId": "mega-omega~client-id-1773735061000",  
  "exchangeCode": "BINANCE",  
  "pairCode": "ETHUSDT",  
  "profiles": [  
    {  
      "code": "my-profile-code",  
      "multiplier": 1  
    }  
  ],  
  "side": "long",  
  "orderType": "limit",  
  "orderTypeSettings": null,  
  "takeProfitOrderType": "market",  
  "stopLossOrderType": "market",  
  "price": 1234.56,  
  "timeToLive": 60,  
  "amountPerTrade": 100,  
  "amountPerTradeType": "base",  
  "leverage": 1,  
  "extraOrderCount": 3,  
  "extraOrderDeviation": 0.002,  
  "extraOrderVolumeMultiplier": 1.25,  
  "extraOrderDeviationMultiplier": 1.15,  
  "extraOrderCostAveraging": "base",  
  "applyDcaForFirstSafetyOrder": false,  
  "takeProfits": [  
    {  
      "portfolio": 0.5,  
      "priceDeviation": 0.001,  
      "price": null  
    },  
    {  
      "portfolio": 0.5,  
      "priceDeviation": 0.3,  
      "price": null  
    }  
  ],  
  "takeProfitBaseOn": "average_price",  
  "stopLoss": 0.05,  
  "stopLossPrice": 123.21,  
  "stopLossBaseOn": "entry_order",  
  "stopLossMove": 0.01,  
  "stopLossMoveExecute": -0.005,  
  "trailingStopActivation": 0.02,  
  "trailingStopExecute": 0.01,  
  "reduceOnly": true,  
  "keepPositionOpen": true,  
  "placeConditionalOrdersOnExchange": false  
});  
  
let config = {  
  method: 'post',  
  maxBodyLength: Infinity,  
  url: 'https://trade.3commas.io/open_api/strategies/trade',  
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
