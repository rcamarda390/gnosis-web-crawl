---



Supported market data

**code**string

Exchange market identifier.

**Example:** `ETHUSDT`

**viewSymbol**string

Exchange market human readable symbol.

**Example:** `ETH/USDT`

**expiry**integer | nullnullable

UTC timestamp in milliseconds of market expiration.

**Example:** `null`

**ask**float | nullnullable

Market ticker ask price

**Example:** `1.4872`

**bid**float | nullnullable

Market ticker bid price

**Example:** `1.4872`

**last**float | nullnullable

Market ticker last price

**Example:** `1.4872`

**currencies** object

**type**string

Market type.  
`spot` - spot market.  
`future` - futures/swap market.

**Possible values:** [`spot`, `future`]

**Example:** `spot`

  
  


---

Market — REST API

```
{  
  "code": "ETHUSDT",  
  "viewSymbol": "ETH/USDT",  
  "expiry": null,  
  "ask": 1.4872,  
  "bid": 1.4872,  
  "last": 1.4872,  
  "currencies": {  
    "base": "ETH",  
    "quote": "USDT"  
  },  
  "type": "spot"  
}
```
