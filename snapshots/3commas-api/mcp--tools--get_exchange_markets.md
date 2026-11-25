---

### Description

**Based on:** /docs/rest-api/get-markets

Get available trading markets (symbols) for one or more exchanges in 3Commas.

Use to ask about:

* markets on specific exchanges
* trading pairs (e.g. BTC/USDT, ETH/USDT)
* available symbols on an exchange
* what can be traded on Binance, OKX, MEXC, etc.

Prompt example

Get trading markets for BINANCE and BYBIT

### Input Schema

The Input Schema Provided to LLM.

```
{  
  "inputSchema": {  
    "type": "object",  
    "properties": {  
      "exchanges": {  
        "type": "array",  
        "maxItems": 100,  
        "uniqueItems": true,  
        "items": {  
          "type": "string",  
          "minLength": 1,  
          "maxLength": 255  
        },  
        "description": "Optional array of exchange codes (e.g. ['BINANCE','BINANCE_FUTURES','BYBIT']). If omitted or empty ([]), markets from all exchanges will be returned."  
      },  
      "search": {  
        "type": "string",  
        "minLength": 2,  
        "maxLength": 50,  
        "description": "Case-insensitive substring of a pair code or symbol. Filters the MCP response after fetching markets."  
      }  
    },  
    "additionalProperties": false  
  }  
}
```

*We are continuously improving the platform, and new endpoints and features will be added soon to make your automated trading more flexible and efficient.*

* Description
* Input Schema
