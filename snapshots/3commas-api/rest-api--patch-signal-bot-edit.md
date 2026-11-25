---





**Permissions:** signal\_bot:write

**Weight:** 10

```
PATCH

## https://trade.3commas.io/open_api/signal_bots/:code/edit
```

Update your Signal Bot using the complete cabinet upsert payload. The bot must belong to the authenticated trader.

## Request

### Path Parameters

**code** stringrequired

Signal Bot code returned by create or findMany.

### Header Parameters

**X-Recv-Window** string

How long in milliseconds the request remains valid. (Value range: [1; 60000]; Default: 10000)

**Example:** `20000`

* application/json

### Body**required**

**name**stringrequired

Name shown in the cabinet.

**Example:** `My Signal Bot`

**about**string | nullnullable

Optional description shown with the bot.

**time**stringrequired

Signal timeframe, for example 5M.

**Example:** `5M`

**exchanges** objectrequired

**multipleEntries**booleanrequired

Allow repeated same-side entries for a pair; when false, an existing same-side position blocks another entry.

**dynamicPair**booleanrequired

Uses the pair named by each signal when the brand enables Dynamic pair. If the brand does not offer this feature, true is rejected.

**swingTrade**booleanrequired

An opposite Enter Long or Enter Short alert can close or reverse the position; ordinary Exit Long and Exit Short alerts are disabled in this mode.

**maxOpenPositions**number | nullnullable

Maximum positions this bot may keep open at once.

**alertSettingsType**stringrequired

Alert body format: message sends a plain-text action code and uses the bot's saved amount; base\_json sends JSON with code, required amountPerTrade and amountPerTradeType for entry; advanced\_json sends JSON with code and trading settings. GET /open\_api/signal\_bots/{code}/alerts returns a webhook URL and matching body examples for this bot. trading\_view\_strategy uses its strategy JSON template.

**Possible values:** [`message`, `base_json`, `advanced_json`]

**signalSource**stringrequired

Webhook source in the URL /bot/{signalSource}. Default brand: trading\_view, trading\_view\_strategy, take\_profit\_com, runbot, custom, other; 3Commas: trading\_view, trading\_view\_strategy, custom, other. GET /open\_api/signal\_bots/{code}/alerts returns the full URL and action codes. Post the selected alert body to that external URL; custom requires an approved source IP. The webhook accepts a signal asynchronously; HTTP success is not an order fill.

**Example:** `trading_view`

**simulateSignal**stringdeprecated

Default side used by the cabinet's signal simulation control.

**Possible values:** [`long`, `short`, `wait`]

**Default value:** `wait`

**maxCapitalUsdCents**integer | nullnullable

Maximum capital in US dollar cents.

**Possible values:** `>= 1`

**amountPerTrade**number

Saved entry amount for message alerts only, in amountPerTradeType units. base\_json and advanced\_json take entry amounts from each signal; editing this field does not change those bots.

**Possible values:** `>= 0`

**amountPerTradeType**string

Unit of the message-alert entry amount. For one spot pair: base (BTC in BTC/USDT), quote (USDT), or percents. For one derivative pair: quote, contracts, or percents. For multiple pairs: $ or percents. Open API converts these to cabinet units.

**Possible values:** [`base`, `quote`, `contracts`, `$`, `percents`]

**orderType**string

Entry order type.

**Possible values:** [`market`, `limit`, `best_bid_ask_limit`]

**orderTypeSettings** objectnull

**limitOrderPriceType**string | nullnullable

Ticker price used as the limit-order reference: bid, ask or last.

**Possible values:** [`bid`, `ask`, `last`, `null`]

**limitOrderPriceDeviation**number | nullnullable

Distance from the reference price for a limit entry order.

**Possible values:** `> 0`

**limitOrderPriceDeviationType**string | nullnullable

Price deviation in the quote currency or as a percentage fraction; quote is converted to the cabinet base unit.

**Possible values:** [`quote`, `percents`, `null`]

**timeToLive**integer | nullnullable

Order lifetime in minutes.

**Possible values:** `>= 5` and `<= 20160`

**takeProfits** object[]

**takeProfitBaseOn**string

Price used as the base for take-profit targets.

**Possible values:** [`entry_order`, `average_price`]

**Default value:** `average_price`

**takeProfitOrderType**string

Order type used to take profit.

**Possible values:** [`market`, `best_bid_ask_limit`]

**takeProfitOrderTypeSettings** objectnull

**stopLoss**number | nullnullable

Stop loss as a fraction; minimum 0.01% (send 0.0001).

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

**reduceOnly**boolean

Restrict orders to reducing the position; required for base\_json and message alerts.

**keepPositionOpen**boolean

Keep monitoring a position without take profit or stop loss; required for base\_json and message alerts.

**placeConditionalOrdersOnExchange**boolean

Place conditional exit orders on the exchange; required for base\_json and message alerts.

**extraOrderCount**integer | nullnullable

Maximum entry orders including the initial entry; 5 permits the entry and four extra orders.

**Possible values:** `>= 1` and `<= 30`

**extraOrderDeviation**number | nullnullable

Price spacing before an extra order, as a fraction (0.8% = 0.008). Long orders follow falling prices; Short orders follow rising prices.

**Possible values:** `>= 0.001` and `<= 0.2`

**extraOrderVolumeMultiplier**number | nullnullable

Scales successive extra-order sizes. The first extra order receives it in Order Averaging mode; Position Averaging starts with the initial size.

**Possible values:** `>= 0.1` and `<= 10`

**extraOrderDeviationMultiplier**number | nullnullable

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

## Responses

* 200
* 401
* 405
* 429
* 500

Signal Bot saved using the cabinet upsert flow.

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
  "name": "My Signal Bot",  
  "about": "string",  
  "time": "5M",  
  "exchanges": {},  
  "multipleEntries": true,  
  "dynamicPair": true,  
  "swingTrade": true,  
  "maxOpenPositions": 0,  
  "alertSettingsType": "message",  
  "signalSource": "trading_view",  
  "maxCapitalUsdCents": 0,  
  "amountPerTrade": 0,  
  "amountPerTradeType": "base",  
  "orderType": "market",  
  "orderTypeSettings": "Unknown Type: object,null",  
  "limitOrderPriceType": "bid",  
  "limitOrderPriceDeviation": 0,  
  "limitOrderPriceDeviationType": "quote",  
  "timeToLive": 0,  
  "takeProfits": [  
    {  
      "price": 0,  
      "priceDeviation": 0,  
      "portfolio": 0  
    }  
  ],  
  "takeProfitBaseOn": "average_price",  
  "takeProfitOrderType": "market",  
  "takeProfitOrderTypeSettings": "Unknown Type: object,null",  
  "stopLoss": 0,  
  "stopLossBaseOn": "entry_order",  
  "stopLossOrderType": "market",  
  "stopLossOrderTypeSettings": "Unknown Type: object,null",  
  "stopLossMove": 0,  
  "stopLossMoveExecute": 0,  
  "trailingStopActivation": 0,  
  "trailingStopExecute": 0,  
  "reduceOnly": true,  
  "keepPositionOpen": true,  
  "placeConditionalOrdersOnExchange": true,  
  "extraOrderCount": 0,  
  "extraOrderDeviation": 0,  
  "extraOrderVolumeMultiplier": 0,  
  "extraOrderDeviationMultiplier": 0,  
  "extraOrderCostAveraging": "base",  
  "extraOrderType": "market",  
  "applyDcaForFirstSafetyOrder": false  
});  
  
let config = {  
  method: 'patch',  
  maxBodyLength: Infinity,  
  url: 'https://trade.3commas.io/open_api/signal_bots/:code/edit',  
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
