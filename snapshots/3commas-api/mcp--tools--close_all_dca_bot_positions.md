---

### Description

Request closing all open DCA Bot positions while leaving the bot in its current state. It can open new positions later. The response confirms the request, not exchange fills.

**Required permission:** `dca_bot:write`.

Prompt example

Close all positions of DCA Bot `bot-code`.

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
