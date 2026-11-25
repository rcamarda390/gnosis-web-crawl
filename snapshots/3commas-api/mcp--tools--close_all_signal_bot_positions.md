---

### Description

Request closing every open position of a Signal Bot. The bot stays enabled or paused as it was and may open new positions later. The response confirms the request, not exchange fills. Check positions after calling.

**Required permission:** `signal_bot:write`.

Prompt example

Close all open positions of Signal Bot `bot-code`, then show me what remains.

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
