---

### Description

**Based on:** /docs/rest-api/get-signal-bot

Get a Signal Bot by its code. This tool returns the bot settings. This tool runs on 3Commas.

**Required permission:** `signal_bot:read`.

Prompt example

Show the Signal Bot with code `bot-code`.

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
