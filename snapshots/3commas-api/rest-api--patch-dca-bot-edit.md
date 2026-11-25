---





**Permissions:** dca\_bot:write

**Weight:** 10

```
PATCH

## https://trade.3commas.io/open_api/dca_bots/:code/edit
```

Edit your DCABot with the complete cabinet upsert payload. The bot must belong to the authenticated trader.

## Request

### Path Parameters

**code** stringrequired

DCABot code returned by findMany.

### Header Parameters

**X-Recv-Window** string

How long in milliseconds the request remains valid. (Value range: [1; 60000]; Default: 10000)

**Example:** `20000`

* application/json

### Body**required**

**name**stringrequired

Name shown in the cabinet.

**Example:** `My DCA Bot`

**exchangeCode**stringrequired

Enabled exchange code.

**Example:** `BINANCE`

**pairsCodes**string[]required

Trading pair codes on the selected exchange.

**Possible values:** `>= 1`

**Example:** `["BTCUSDT"]`

**profilesCodes**string[]required

API profile codes for the selected exchange.

**Possible values:** `>= 1`

**Example:** `["my-profile-code"]`

**dcaTradingType**stringrequired

Trade long, short or both directions.

**Possible values:** [`long`, `short`, `both`]

**amountPerTrade**numberrequired

Amount used for each entry order, in amountPerTradeType units.

**Possible values:** `> 0`

**amountPerTradeType**string

Unit of amountPerTrade. base is BTC and quote is USDT in BTC/USDT; Open API converts these to cabinet units. Spot: base, quote, $, percents. Derivative: quote, $, percents.

**Possible values:** [`base`, `quote`, `$`, `percents`]

**amountPerTradeMultiplier**number | nullnullable

Order amount multiplier on derivative exchanges.

**Possible values:** `>= 0.1` and `<= 125`

**Default value:** `0.1`

**orderType**string

Entry order type. Limit is available when the account permits limit entries.

**Possible values:** [`market`, `limit`, `best_bid_ask_limit`]

**orderTypeSettings** objectnull

**entrySignalCondition**string

immediate starts without an indicator; indicator requires one to five distinct indicators. immediate cannot be combined with dcaTradingType both.

**Possible values:** [`immediate`, `indicator`]

**indicators** object[]

**advancedIndicators**boolean

true uses supplied RSI/MACD/BB periods, thresholds, conditions and triggers; false applies server defaults. price\_change.priceDeviation is always required.

**Default value:** `false`

**extraOrderCount**integerrequired

Maximum entry orders including the initial entry; 5 permits the entry and four extra orders.

**Possible values:** `>= 1` and `<= 30`

**extraOrderDeviation**numberrequired

Price spacing before an extra order, as a fraction (0.8% = 0.008). Long orders follow falling prices; Short orders follow rising prices.

**Possible values:** `>= 0.001` and `<= 0.2`

**extraOrderVolumeMultiplier**numberrequired

Scales successive extra-order sizes. The first extra order receives it in Order Averaging mode; Position Averaging starts with the initial size.

**Possible values:** `>= 0.1` and `<= 10`

**extraOrderDeviationMultiplier**numberrequired

Scales successive extra-order price spacing. Order Averaging applies it to the first extra order; Position Averaging starts with unmultiplied spacing.

**Possible values:** `>= 0.1` and `<= 10`

**extraOrderCostAveraging**string | nullnullable

Conventional asset used as the amount reference: base keeps the traded-asset quantity (BTC in BTC/USDT); quote keeps its cost (USDT). Exchange rules round final orders.

**Possible values:** [`base`, `quote`, `null`]

**extraOrderType**string | nullnullable

market waits until price crosses the calculated level, then submits at the current price; limit places a resting order at that level, including the first extra order immediately after entry.

**Possible values:** [`market`, `limit`, `null`]

**applyDcaForFirstSafetyOrder**boolean

UI DCA mode: true = Order Averaging, applying size and spacing multipliers to the first extra order; false = Position Averaging, starting that order with the initial size and unmultiplied spacing.

**Default value:** `false`

**takeProfits** object[]required

**takeProfitBaseOn**string

Price used as the base for take-profit targets.

**Possible values:** [`entry_order`, `average_price`]

**Default value:** `average_price`

**takeProfitOrderType**string

Order type used to take profit.

**Possible values:** [`market`, `best_bid_ask_limit`]

**takeProfitOrderTypeSettings** objectnull

**stopLoss**number | nullnullable

Price loss that triggers stop loss, as a fraction (2% = 0.02). Minimum 0.01% (send 0.0001).

**Possible values:** `>= 0.0001`

**stopLossBaseOn**string

Price used as the base for stop loss.

**Possible values:** [`entry_order`, `average_price`]

**Default value:** `entry_order`

**stopLossOrderType**string

Order type used to execute stop loss.

**Possible values:** [`market`, `best_bid_ask_limit`]

**stopLossOrderTypeSettings** objectnull

**stopLossMove**number | nullnullable

Favorable price move from entry that triggers a one-time stop-loss update when monitored: Long rises, Short falls. Send a fraction (2% = 0.02).

**Possible values:** `> 0`

**stopLossMoveExecute**number | nullnullable

New stop-loss price relative to entry: Long adds this fraction, Short subtracts it. If omitted, move to current average entry price; when set, it must be below stopLossMove.

**trailingStopActivation**number | nullnullable

Favorable price move that activates trailing stop, as a fraction (2% = 0.02).

**Possible values:** `> 0`

**trailingStopExecute**number | nullnullable

Trailing-stop price distance after activation, as a fraction (2% = 0.02).

**Possible values:** `> 0`

**priceDeviation**number | nullnullable

Limit-entry price distance from the last price, as a fraction.

**Possible values:** `> 0`

**maxOpenPositions**integer | nullnullable

Maximum positions this bot may keep open at once.

**Possible values:** `>= 1`

**leverage**number | nullnullable

Leverage configured for the bot.

**Possible values:** `>= 1` and `<= 125`

**exchangeLeverage**number | nullnullable

Leverage setting applied on the exchange.

**Possible values:** `>= 1` and `<= 125`

**maxRequiredAmount**string | nullnullable

Client-side required-amount estimate stored with the bot.

## Responses

* 200
* 401
* 405
* 429
* 500

DCABot saved through the cabinet upsert flow. The response repeats the submitted payload and does not include the generated bot code; use findMany to obtain it.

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
  "name": "My DCA Bot",  
  "exchangeCode": "BINANCE",  
  "pairsCodes": [  
    "BTCUSDT"  
  ],  
  "profilesCodes": [  
    "my-profile-code"  
  ],  
  "dcaTradingType": "long",  
  "amountPerTrade": 20,  
  "amountPerTradeType": "quote",  
  "orderType": "market",  
  "entrySignalCondition": "immediate",  
  "applyDcaForFirstSafetyOrder": false,  
  "extraOrderCount": 20,  
  "extraOrderDeviation": 0.008,  
  "extraOrderVolumeMultiplier": 1,  
  "extraOrderDeviationMultiplier": 1.2,  
  "extraOrderCostAveraging": "base",  
  "takeProfits": [  
    {  
      "priceDeviation": 0.02,  
      "portfolio": 1  
    }  
  ],  
  "leverage": 1,  
  "advancedIndicators": false  
});  
  
let config = {  
  method: 'patch',  
  maxBodyLength: Infinity,  
  url: 'https://trade.3commas.io/open_api/dca_bots/:code/edit',  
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
