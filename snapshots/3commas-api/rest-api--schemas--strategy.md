---



Trading strategy data

**strategyId**string

Unique strategy identification.

**Example:** `69b90c95d669b08f54756bd1`

**type**boolean

Strategy entry order side.  
`true` ⇒ SHORT  
`false` ⇒ LONG

**Example:** `false`

**clientId**string | nullnullable

Provided by user unique strategy identifier.

**Possible values:** `>= 32 characters` and `<= 64 characters`, Value must match regular expression `^[~=\-a-zA-Z0-9]+$`

**Example:** `mega-omega~client-id-1773735061000`

**status**string

Strategy state.

**Possible values:** [`new`, `entered`, `completed`, `canceled`, `cancelling`, `panic_exited`, `panic_exiting`, `unlinked`, `failed`]

**Example:** `entered`

**orderType**string

Entry order type

**Possible values:** [`market`, `limit`, `best_bid_ask_limit`]

**Example:** `limit`

**orderTypeSettings** objectnullable

**takeProfitOrderType**string

Take Profit order type

**Possible values:** [`market`, `best_bid_ask_limit`]

**Example:** `market`

**takeProfitOrderTypeSettings** objectnullable

**stopLossOrderType**string

Stop Loss order type

**Possible values:** [`market`, `best_bid_ask_limit`]

**Example:** `market`

**stopLossOrderTypeSettings** objectnullable

**strategyGroupType**string

Strategy group.

**Possible values:** [`classic`, `dca`]

**Example:** `classic`

**price**number

Entry reference price in the pair quote currency (legacy base). Before a fill it is the planned entry price; after fills it is recalculated from filled profile entry prices weighted by their USD entry volumes, including DCA/scale-in fills. It is not the current market price.

**Example:** `0.2745`

**lastPrice**number | nullnullable

Last price.

**Example:** `0.2744`

**exchange** object

**pair**string

Market symbol.

**Example:** `ADAUSDT`

**pairType**string

Market type. (`future` describes swap and futures markets)

**Possible values:** [`spot`, `future`]

**Example:** `future`

**pairSymbols**object

Market currencies.

**Example:** `{"base":"ADA","quote":"USDT"}`

**portfolioType**string

Initial amount calculated by portfolio or fixed amount provided.

**Possible values:** [`fixed`, `percents`]

**Example:** `fixed`

**portfolio**number

Averaged entry portfolio. In hundredth percentage. Range: (0; 1] -> from 0% to 100%.

**Example:** `0.001`

**fixedAmount**number

Averaged fixed amount.

**Example:** `11`

**initFixedAmount**number

Initial fixed amount.

**Example:** `11`

**initFixedAmountSymbol**string

`contracts` - trade amount provided in contracts. Only for futures/swap markets.  
`percents` - trade amount provided in portfolio percents ratio. Range: (0; 1] -> from 0% to 100%.  
`$` - trade amount provided in $.  
`quote` - trade amount provided in Exchange `quote` currency.  
`base` - trade amount provided in Exchange `base` currency.

**Possible values:** [`quote`, `base`, `$`, `percents`, `contracts`]

**Example:** `$`

**amountMultiplier**number

Entry amount multiplier.

**Example:** `1`

**leverage**number

Leverage reference.

**Example:** `1`

**initialLeverage**number

Initial leverage reference.

**Example:** `1`

**totalEntryAmount**number

Entry orders amount sum.

**Example:** `404`

**totalExitAmount**number

Exit orders amount sum.

**Example:** `404`

**totalEntryCost**number

Entry orders cost sum.

**Example:** `110.8984`

**totalExitCost**number

Exit orders cost sum.

**Example:** `110.8436`

**totalEntryVolume**number

Entry orders $ cents volume sum.

**Example:** `11089`

**totalExitVolume**number

Exit orders $ cents volume sum.

**Example:** `11083`

**totalEntryCommission**number

Entry orders amount commission sum.

**Example:** `0.1616`

**totalExitCommission**number

Exit orders amount commission sum.

**Example:** `0.1616`

**totalEntryCommissionCost**number

Entry orders cost commission sum.

**Example:** `0.04435936`

**totalExitCommissionCost**number

Exit orders cost commission sum.

**Example:** `0.04433744`

**totalEntryCommissionVolume**number

Entry orders commission sum in $.

**Example:** `0.04435936`

**totalExitCommissionVolume**number

Exit orders commission sum in $.

**Example:** `0.04433744`

**totalProfitLoss**number

Commission included Profit/Loss in $ basis points. (1 Basis Point = 0.0001$)

**Example:** `-1256`

**weightedProfitLoss**number | nullnullable

Resolved ROI percentage.

**Example:** `-0.00117163`

**currentPosition**number

Price PnL in percentage points, not position size: 5 means +5%. While open, approximately (lastPrice - price) / price × 100 for Long, reversed for Short; the monitor may compare bid, ask or last. This value alone does not give position value or total USD PnL.

**Example:** `-0.1132654`

**createdAt**string

Strategy created at. (Datetime in RFC3339 string format)

**Example:** `2026-03-05T09:10:02+02:00`

**updatedAt**string

Strategy last updated at. (Datetime in RFC3339 string format)

**Example:** `2026-03-05T09:15:35+02:00`

**enteredAt**string

Strategy entered at. (Datetime in RFC3339 string format)

**Example:** `2026-03-05T09:10:03+02:00`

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

**extraOrderType**string

Extra order type

**Possible values:** [`null`]

**extraOrderCompletedCount**number | nullnullable

Number of completed DCA orders.

**Example:** `2`

**exitTriggeredOrder**string

Exit trigger emitter.

**Example:** `panic_exit`

**takeProfits** object[]

**takeProfitBaseOn**string

Take profits price averaging condition.

**Possible values:** [`entry_order`, `average_price`]

**Default value:** `average_price`

**stopLoss**number | nullnullable

Initial calculated stop-loss price in the pair's quote currency. This may remain null when a stop loss is added later by editing the strategy; use updatedStopLoss for the current trigger price.

**Example:** `0.25992`

**updatedStopLoss**number | nullnullable

Current stop-loss trigger price in the pair's quote currency, including later edits and break-even moves. Use this field to display the active stop loss.

**Example:** `0.25992`

**stopLossStatus**string

Stop loss trigger state.

**Possible values:** [`not triggered`, `triggered`, `completed`]

**Example:** `not triggered`

**stopLossBaseOn**string

Stop loss price averaging condition.

**Possible values:** [`entry_order`, `average_price`]

**Default value:** `entry_order`

**stopLossMove** objectnullable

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

**paperTrading**boolean

Demo trading or not.

**Example:** `true`

**createdBy**string

From which tool or entrypoint strategy was created.

**Possible values:** [`open_api`, `terminal`, `signal_bot`, `signal_provider_channel`]

**Example:** `open_api`

**timeToLive**number | nullnullable

Limit order time in force value in minutes.

**Example:** `null`

**precision** objectnullable

**highestReachedPrice** objectnullable

**lowestReachedPrice** objectnullable

**exitTrigger** objectnullable

**entryTrigger** objectnullable

**creationTrigger** objectnullable

**trader** object

**signalBot** objectnullable

**profileStrategies** object[]

  
  


---

Strategy — REST API

```
{  
  "strategyId": "69b90c95d669b08f54756bd1",  
  "type": false,  
  "clientId": "mega-omega~client-id-1773735061000",  
  "status": "entered",  
  "orderType": "limit",  
  "orderTypeSettings": null,  
  "takeProfitOrderType": "market",  
  "takeProfitOrderTypeSettings": null,  
  "stopLossOrderType": "market",  
  "stopLossOrderTypeSettings": null,  
  "strategyGroupType": "classic",  
  "price": 0.2745,  
  "lastPrice": 0.2744,  
  "exchange": {  
    "code": "BINANCE"  
  },  
  "pair": "ADAUSDT",  
  "pairType": "future",  
  "pairSymbols": {  
    "base": "ADA",  
    "quote": "USDT"  
  },  
  "portfolioType": "fixed",  
  "portfolio": 0.001,  
  "fixedAmount": 11,  
  "initFixedAmount": 11,  
  "initFixedAmountSymbol": "$",  
  "amountMultiplier": 1,  
  "leverage": 1,  
  "initialLeverage": 1,  
  "totalEntryAmount": 404,  
  "totalExitAmount": 404,  
  "totalEntryCost": 110.8984,  
  "totalExitCost": 110.8436,  
  "totalEntryVolume": 11089,  
  "totalExitVolume": 11083,  
  "totalEntryCommission": 0.1616,  
  "totalExitCommission": 0.1616,  
  "totalEntryCommissionCost": 0.04435936,  
  "totalExitCommissionCost": 0.04433744,  
  "totalEntryCommissionVolume": 0.04435936,  
  "totalExitCommissionVolume": 0.04433744,  
  "totalProfitLoss": -1256,  
  "weightedProfitLoss": -0.00117163,  
  "currentPosition": -0.1132654,  
  "createdAt": "2026-03-05T09:10:02+02:00",  
  "updatedAt": "2026-03-05T09:15:35+02:00",  
  "enteredAt": "2026-03-05T09:10:03+02:00",  
  "extraOrderCount": 3,  
  "extraOrderDeviation": 0.002,  
  "extraOrderVolumeMultiplier": 1.25,  
  "extraOrderDeviationMultiplier": 1.15,  
  "extraOrderCostAveraging": "base",  
  "applyDcaForFirstSafetyOrder": false,  
  "extraOrderType": null,  
  "extraOrderCompletedCount": 2,  
  "exitTriggeredOrder": "panic_exit",  
  "takeProfits": [  
    {  
      "price": 0.2747,  
      "status": "not triggered",  
      "portfolio": 0.5,  
      "hasExecutionErrors": false  
    }  
  ],  
  "takeProfitBaseOn": "average_price",  
  "stopLoss": 0.25992,  
  "updatedStopLoss": 0.25992,  
  "stopLossStatus": "not triggered",  
  "stopLossBaseOn": "entry_order",  
  "stopLossMove": {  
    "price": null,  
    "executePrice": null,  
    "status": "not triggered",  
    "triggeredAt": null  
  },  
  "trailingStopActivation": 0.02,  
  "trailingStopExecute": 0.01,  
  "reduceOnly": true,  
  "keepPositionOpen": true,  
  "placeConditionalOrdersOnExchange": false,  
  "paperTrading": true,  
  "createdBy": "open_api",  
  "timeToLive": null,  
  "precision": {  
    "base": 8,  
    "quote": 8,  
    "price": 4,  
    "amount": 0,  
    "origin": {  
      "base": 1e-8,  
      "price": 0.0001,  
      "quote": 1e-8,  
      "amount": 1  
    }  
  },  
  "highestReachedPrice": {  
    "price": 0.2746,  
    "timestamp": 1772694803007  
  },  
  "lowestReachedPrice": {  
    "price": 0.2735,  
    "timestamp": 1772694610722  
  },  
  "exitTrigger": {  
    "code": "cabinet_panic_exit",  
    "createdAt": "2026-03-05T09:15:42+02:00",  
    "details": {}  
  },  
  "entryTrigger": {  
    "code": "cabinet_market_enter",  
    "createdAt": "2026-03-05T09:15:42+02:00",  
    "details": {}  
  },  
  "creationTrigger": {  
    "code": "open_api_strategy_trade",  
    "createdAt": "2026-03-05T09:15:42+02:00",  
    "details": {}  
  },  
  "trader": {  
    "id": 2  
  },  
  "signalBot": {  
    "code": "ffasw123vas",  
    "name": "Mega-Omega-Signal-Bot-1234",  
    "isMultiplePair": false,  
    "fixedOrderAmountSymbol": "$"  
  },  
  "profileStrategies": [  
    {  
      "profileStrategyId": "69b90c95d669b08f54756bd1",  
      "status": "entered",  
      "entryPrice": 0.2745,  
      "exitPrice": 0.2744,  
      "profile": {  
        "name": "My-API-Account",  
        "code": "1234abcde"  
      },  
      "initialEntryAmount": 404,  
      "multiplier": 1,  
      "amount": 404,  
      "exitAmount": 404,  
      "cost": 110.8984,  
      "totalExitCost": 110.8436,  
      "entryVolume": 11089,  
      "exitVolume": 11083,  
      "entryCommission": 0.1616,  
      "exitCommission": 0.1616,  
      "entryCommissionCost": 0.04435936,  
      "exitCommissionCost": 0.04433744,  
      "entryCommissionUSD": 0.04435936,  
      "exitCommissionUSD": 0.04433744,  
      "profitLoss": -1256,  
      "exitPnl": -369,  
      "info": "Order#[69a92d9ea76468fbb286b4b0] completed",  
      "errorTransKey": null,  
      "partialFill": 1,  
      "trailingStopActivationPrice": null,  
      "trailingStopExecutePrice": null,  
      "issues": {},  
      "buyOrders": [  
        {  
          "orderId": "69a92d9ea76468fbb286b4b0",  
          "type": false,  
          "initTradeType": "market",  
          "tradeType": "market",  
          "orderTypeSettings": null,  
          "orderGroup": "entry",  
          "status": "opened",  
          "createdAt": "2026-03-05T09:10:02+02:00",  
          "updatedAt": "2026-03-05T09:10:02+02:00",  
          "price": 0.2744,  
          "amount": 404,  
          "cost": 110.8984,  
          "volume": 11089,  
          "commission": 0.1616,  
          "commissionCost": 0.04435936,  
          "commissionUSD": 0.04433744,  
          "triggeredBy": "entry",  
          "errorTransKey": null,  
          "errorMessage": null  
        }  
      ],  
      "sellOrders": []  
    }  
  ]  
}
```
