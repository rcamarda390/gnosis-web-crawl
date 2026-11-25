---



API Profile

**exchange** object

**code**string

API profile code.

**Example:** `1234abcde`

**masterCode**string

API profile master code.

**Example:** `432yhffazgd1234abcde`

**status**string

API profile status.

**Possible values:** [`active`, `no_assets`, `error`, `disabled`]

**Example:** `active`

**name**string

API profile name.

**Example:** `My-API-Account`

**demo**boolean

Is Demo trading API or not.

**Example:** `false`

**balance** object

  
  


---

ApiProfile — REST API

```
{  
  "exchange": {  
    "code": "BINANCE",  
    "name": "BINANCE-SPOT"  
  },  
  "code": "1234abcde",  
  "masterCode": "432yhffazgd1234abcde",  
  "status": "active",  
  "name": "My-API-Account",  
  "demo": false,  
  "balance": {  
    "assets": {  
      "USDT": {  
        "free": 314.14,  
        "used": 0,  
        "total": 314.14  
      }  
    },  
    "collateral": {  
      "free": 314.14,  
      "used": 0,  
      "total": 314.14  
    }  
  }  
}
```
