---



Order data

**orderId**string

Unique order identification.

**Example:** `69a92d9ea76468fbb286b4b0`

**type**boolean

Order side.  
`true` ⇒ SHORT  
`false` ⇒ LONG

**Example:** `false`

**initTradeType**string | nullnullable

Order initial requested trade type.

**Possible values:** [`market`, `limit`, `best_bid_ask_limit`]

**Example:** `market`

**tradeType**string | nullnullable

Order executed trade type.

**Possible values:** [`market`, `limit`]

**Example:** `market`

**orderTypeSettings** objectnull

**orderGroup**string

Order group.

**Possible values:** [`entry`, `entry_cancel`, `exit_cancel`, `exit`, `extra`, `scale_in`, `scale_out`]

**Example:** `entry`

**status**string

Order state.

**Possible values:** [`new`, `canceled`, `submitted`, `opened`, `completed`, `failed`]

**Example:** `opened`

**createdAt**string | nullnullable

Order created on exchange at. (Datetime in RFC3339 string format)

**Example:** `2026-03-05T09:10:02+02:00`

**updatedAt**string | nullnullable

Order last update received at. (Datetime in RFC3339 string format)

**Example:** `2026-03-05T09:10:02+02:00`

**price**number | nullnullable

Limit or exchange averaged price.

**Example:** `0.2744`

**amount**number | nullnullable

Initial/Filled amount.

**Example:** `404`

**cost**number | nullnullable

Initial/Filled cost.

**Example:** `110.8984`

**volume**number | nullnullable

Initial/Filled $ cents volume.

**Example:** `11089`

**commission**number | nullnullable

Amount commission.

**Example:** `0.1616`

**commissionCost**number | nullnullable

Cost commission.

**Example:** `0.04435936`

**commissionUSD**number | nullnullable

$ commission.

**Example:** `0.04433744`

**triggeredBy**string | nullnullable

Trigger emitter code.

**Example:** `entry`

**errorTransKey**string | nullnullable

Known exchange error code.

**Example:** `null`

**errorMessage**string | nullnullable

Exchange original error.

**Example:** `null`

  
  


---

Order — REST API

```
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
```
