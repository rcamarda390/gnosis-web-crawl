---

### Description

**Based on:** /docs/rest-api/start-signal-bot

Start a disabled bot or resume a bot paused in exit-only mode. Signal processing can open new positions after this call. The same ownership, subscription and active-bot checks as the cabinet apply. An already active bot returns an error.

**Required permission:** `signal_bot:write`.

Prompt example

Start my Signal Bot with code `bot-code`.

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
