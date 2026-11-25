---





**Permissions:** strategy:write

**Weight:** 10

```
PATCH

## https://trade.3commas.io/open_api/strategies/:id/edit
```

Edit trading strategy.   
This endpoint allows to edit specific trade fields if it is possible due to trade state.  
You can provide only those fieldsets that you want to edit, no need to pass whole edit object.

## Request

### Path Parameters

**id** stringrequired

Strategy `id` or `clientId`.

**Examples:**

+ Example 1
+ Example 2

**Example:** `69b90c95d669b08f54756bd1`

### Header Parameters

**X-Recv-Window** string

How long in milliseconds the request remains valid. (Value range: [1; 60000]; Default: 10000)

**Example:** `20000`

* application/json

### Body**required**

Edit trade request data.

oneOf

+ EditClassicStrategy
+ EditDcaStrategy

**takeProfitOrderType**string

Take Profit order type

**Possible values:** [`market`, `best_bid_ask_limit`]

**Example:** `market`

**takeProfits** object[]

**takeProfitBaseOn**string

Take profits price averaging condition.

**Possible values:** [`entry_order`, `average_price`]

**stopLossOrderType**string

Stop Loss order type

**Possible values:** [`market`, `best_bid_ask_limit`]

**Example:** `market`

**stopLossPrice**number | nullnullable

Stop Loss trigger strict price.  
\* `LONG` trade range: (0; Last Price)  
\* `SHORT` trade range: (Last Price; +Inf)

**Possible values:** `> 0`

**Example:** `123.21`

**stopLossBaseOn**string

Stop loss price averaging condition.

**Possible values:** [`entry_order`, `average_price`]

**stopLossMovePrice**number | nullnullable

Move to break-even trigger strict price.  
\* `LONG` trade range: (Entry Price; +Inf)  
\* `SHORT` trade range: (0; Entry Price)

Cannot be null when Execute Price provided

**Possible values:** `> 0`

**Example:** `125.67`

**stopLossMoveExecutePrice**number | nullnullable

Move to break-even strict price.  
\* `LONG` trade range: (0; `stopLossMovePrice`)  
\* `SHORT` trade range: (`stopLossMovePrice`; +Inf)

**Possible values:** `> 0`

**Example:** `124.5`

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

**placeConditionalOrdersOnExchange**boolean

Exit conditional orders are placed directly on the exchange.  
Supported on BYBIT-SWAP (USDT-M) and BINANCE-FUTURES (USDT-M).  
Ignored for DCA and for `best_bid_ask_limit` exits.

## Responses

* 202
* 400
* 401
* 404
* 405
* 429
* 500

Action accepted and triggered.

**Response Headers**

* application/json

* Schema
* Example (auto)

**Schema**

**object**object

**Example:** `{"code":202,"result":{"info":"Strategy 'Edit' triggered"}}`

  
  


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
  "takeProfitOrderType": "market",  
  "takeProfits": [  
    {  
      "portfolio": 0.5,  
      "price": 133.33  
    },  
    {  
      "portfolio": 0.5,  
      "price": 144.44  
    }  
  ],  
  "takeProfitBaseOn": "entry_order",  
  "stopLossOrderType": "market",  
  "stopLossPrice": 123.21,  
  "stopLossBaseOn": "entry_order",  
  "stopLossMovePrice": 125.67,  
  "stopLossMoveExecutePrice": 124.5,  
  "trailingStopActivation": 0.02,  
  "trailingStopExecute": 0.01,  
  "reduceOnly": true,  
  "placeConditionalOrdersOnExchange": true  
});  
  
let config = {  
  method: 'patch',  
  maxBodyLength: Infinity,  
  url: 'https://trade.3commas.io/open_api/strategies/:id/edit',  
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
