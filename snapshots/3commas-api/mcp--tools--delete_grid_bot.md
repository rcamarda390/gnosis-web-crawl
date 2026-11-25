---

### Description

**Based on:** /docs/rest-api/delete-grid-bot

Delete a stopped Grid Bot by code. Confirm the deletion with the user first. This tool runs on 3Commas.

**Required permission:** `grid_bot:write`.

Prompt example

Delete my stopped Grid Bot with code `bot-code`.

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
