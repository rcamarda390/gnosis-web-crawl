---

### Description

**Based on:** /docs/rest-api/restart-grid-bot

Restart a fully stopped Grid Bot. Grid Bot AI bots do not offer this action. A blocking API error must be fixed first. Restart can resume automated trading and open positions. No 2FA code is needed, even when Trading 2FA is on.

**Required permission:** `grid_bot:write`.

Prompt example

Restart my stopped Grid Bot `bot-code`.

### Input Schema

```
{  
  "type": "object",  
  "properties": {  
    "code": {  
      "type": "string",  
      "minLength": 1,  
      "description": "Code that identifies the bot, available in bot list results."  
    }  
  },  
  "required": [  
    "code"  
  ],  
  "additionalProperties": false  
}
```

* Description
* Input Schema
