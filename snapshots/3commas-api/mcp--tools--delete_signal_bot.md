---

### Description

**Based on:** /docs/rest-api/delete-signal-bot

Delete a stopped Signal Bot by code. Confirm the deletion with the user first. This tool runs on 3Commas.

**Required permission:** `signal_bot:write`.

Prompt example

Delete my stopped Signal Bot with code `bot-code`.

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
