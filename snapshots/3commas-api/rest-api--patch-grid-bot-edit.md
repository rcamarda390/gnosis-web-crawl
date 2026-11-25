---





**Permissions:** grid\_bot:write

**Weight:** 10

```
PATCH

## https://trade.3commas.io/open_api/grid_bots/:code/edit
```

Edit your Grid Bot with the full settings payload, except for the initial price and grid levels calculated by Open API from the current pair price. The bot must belong to the authenticated trader.

## Request

### Path Parameters

**code** stringrequired

Grid Bot code returned by create or findMany.

### Query Parameters

**gridMarket** stringrequired

**Possible values:** [`spot`, `derivative`]

Grid market used by the cabinet upsert handler. Must match the selected exchange.

### Header Parameters

**X-Recv-Window** string

How long in milliseconds the request remains valid. (Value range: [1; 60000]; Default: 10000)

**Example:** `20000`

* application/json

### Body**required**

**name**stringrequired

Name shown in the cabinet.

**Example:** `My Grid Bot`

**exchangeCode**stringrequired

Enabled exchange code.

**Example:** `BINANCE`

**pairCode**stringrequired

Trading pair code on the selected exchange.

**Example:** `BTCUSDT`

**profilesCodes**string[]required

API profile codes for the selected exchange.

**Possible values:** `>= 1`

**Example:** `["my-profile-code"]`

**gridType**stringrequired

Grid size mode: bounded Interval or expanding Infinite.

**Possible values:** [`interval`, `infinite`]

**gridMethod**stringrequired

Execution method: classic or two-way.

**Possible values:** [`classic`, `two_way`]

**gridTradingType**stringrequired

Trade direction selected in the Grid Bot form.

**Possible values:** [`long`, `short`, `neutral`, `two_way`]

**midPrice**numberrequired

Price separating long and short grid orders. Match the cabinet calculation: Interval Long uses highPrice, Interval Short uses lowPrice, Interval Neutral uses (highPrice + lowPrice) / 2. Infinite Long uses 10000000000, Infinite Short uses 0 (the server-side sentinel), and Infinite Neutral uses the current last price. For Two-way, use the selected middle price from the grid setup; do not use 0 as a generic missing value.

**Possible values:** `>= 0`

**highPrice**number | nullnullable

Upper price boundary for an Interval grid.

**Possible values:** `> 0`

**lowPrice**number | nullnullable

Lower price boundary for an Interval grid.

**Possible values:** `> 0`

**gridPercentStep**numberrequired

Grid step as a fraction (1% = 0.01). Open API uses it with the server's current pair price to calculate grid levels.

**Possible values:** `> 0`

**investmentBase**number | nullnullable

Conventional quote-asset amount allocated to the spot grid (USDT in BTC/USDT).

**Possible values:** `>= 0`

**investmentRef**number | nullnullable

Conventional base-asset amount allocated to the spot grid (BTC in BTC/USDT).

**Possible values:** `>= 0`

**amountPerTrade**numberrequired

Amount used for each entry order, in amountPerTradeType units.

**Possible values:** `> 0`

**amountPerTradeType**stringrequired

quote is the pricing asset; Open API converts it to the cabinet unit. The form offers quote or percents.

**Possible values:** [`quote`, `percents`]

**amountPerTradeMultiplier**number | nullnullable

Order amount multiplier on derivative exchanges.

**Possible values:** `>= 0.1` and `<= 125`

**Default value:** `0.1`

**leverage**number | nullnullable

Leverage configured for the bot.

**Possible values:** `>= 1` and `<= 125`

**exchangeLeverage**number | nullnullable

Leverage setting applied on the exchange.

**Possible values:** `>= 1` and `<= 125`

**signalCode**string | nullnullable

Existing webhook signal code to retain when editing; keep it secret.

**startCondition**string

Start immediately, on an indicator, or after a webhook alert.

**Possible values:** [`immediate`, `indicator`, `webhook_alert`]

**signalSource**string | nullnullable

Signal source for webhook\_alert start condition.

**stopCondition**stringrequired

Actions to take when the bot stops.

**Possible values:** [`stop_only`, `stop_and_close_all`, `stop_and_close_all_and_convert_to_profit_currency`]

**profitCurrencyType**stringrequired

Asset in which grid profit is kept: base is the traded asset; quote is the pricing asset.

**Possible values:** [`base`, `quote`]

**takeProfit**number | nullnullable

Always an absolute USD ($) amount, including spot pairs quoted in another currency. Stops the bot when total PnL reaches this profit; 10 means $10, not 10%.

**Possible values:** `> 0`

**takeProfitOrderType**string

Order type used when taking profit.

**Possible values:** [`market`, `best_bid_ask_limit`]

**takeProfitOrderTypeSettings** objectnull

**stopLoss**number | nullnullable

Always an absolute USD ($) amount, including spot pairs quoted in another currency. Stops the bot when selected PnL reaches this loss; 10 means a loss of $10.

**Possible values:** `> 0`

**stopLossPnlCompareType**string

Choose USD-valued total (realized plus unrealized) or unrealized PnL for the absolute stopLoss threshold.

**Possible values:** [`total`, `unrealized`]

**Default value:** `total`

**trailingStopActivation**number | nullnullable

Always an absolute USD ($) amount. The selected PnL must reach this peak before the bot-level trailing stop activates.

**Possible values:** `> 0`

**trailingStopExecute**number | nullnullable

Always an absolute USD ($) amount. The bot-level trailing stop triggers after the selected PnL drops this far from its peak.

**Possible values:** `> 0`

**trailingStopPnlCompareType**string

Choose USD-valued total or unrealized PnL for the absolute trailing-stop peak and drop thresholds.

**Possible values:** [`total`, `unrealized`]

**Default value:** `total`

**strategyProfitCondition**string

Exit each grid position by take profit or trailing stop.

**Possible values:** [`take_profit`, `trailing_stop`]

**Default value:** `take_profit`

**strategyStopLossFixedPercentRatio**number | nullnullable

Fixed stop-loss distance for each grid position, as a fraction.

**Possible values:** `> 0`

**stopOnOutOfGrid**boolean

Stop the bot when price leaves an Interval grid.

**Default value:** `false`

**pumpProtection**boolean

Classic grid: use market entries instead of resting limits. Two-way grid: when crossing a level from below, enter Long only; from above, enter Short only. This does not guarantee protection from a pump or dump.

**Default value:** `false`

**pumpProtectionOrderType**string

For two-way pump-protected entries, choose market or limit. In classic mode, pumpProtection itself selects market entries.

**Possible values:** [`market`, `limit`]

**Default value:** `market`

**maxRequiredAmount**string | nullnullable

Client-side required-amount estimate stored with the bot.

**indicators** objectnull

## Responses

* 200
* 401
* 405
* 429
* 500

Grid Bot saved through the cabinet upsert flow.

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
  "name": "My Grid Bot",  
  "exchangeCode": "BINANCE",  
  "pairCode": "BTCUSDT",  
  "profilesCodes": [  
    "my-profile-code"  
  ],  
  "gridType": "interval",  
  "gridMethod": "classic",  
  "gridTradingType": "long",  
  "midPrice": 0,  
  "highPrice": 0,  
  "lowPrice": 0,  
  "gridPercentStep": 0,  
  "investmentBase": 0,  
  "investmentRef": 0,  
  "amountPerTrade": 0,  
  "amountPerTradeType": "quote",  
  "amountPerTradeMultiplier": 0.1,  
  "leverage": 0,  
  "exchangeLeverage": 0,  
  "signalCode": "string",  
  "startCondition": "immediate",  
  "signalSource": "string",  
  "stopCondition": "stop_only",  
  "profitCurrencyType": "base",  
  "takeProfit": 0,  
  "takeProfitOrderType": "market",  
  "takeProfitOrderTypeSettings": "Unknown Type: object,null",  
  "stopLoss": 0,  
  "stopLossPnlCompareType": "total",  
  "trailingStopActivation": 0,  
  "trailingStopExecute": 0,  
  "trailingStopPnlCompareType": "total",  
  "strategyProfitCondition": "take_profit",  
  "strategyStopLossFixedPercentRatio": 0,  
  "stopOnOutOfGrid": false,  
  "pumpProtection": false,  
  "pumpProtectionOrderType": "market",  
  "maxRequiredAmount": "string",  
  "indicators": "Unknown Type: object,null"  
});  
  
let config = {  
  method: 'patch',  
  maxBodyLength: Infinity,  
  url: 'https://trade.3commas.io/open_api/grid_bots/:code/edit',  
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
