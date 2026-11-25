---



Classic strategy trade edit request body schema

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

  
  


---

EditClassicStrategy — REST API

```
{  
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
}
```
