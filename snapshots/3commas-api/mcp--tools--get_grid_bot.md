---

### Description

**Based on:** /docs/rest-api/get-grid-bot

Get a Grid Bot by its code. This tool returns cabinet grid data, not a complete editable settings payload. This tool runs on 3Commas.

**Required permission:** `grid_bot:read`.

Prompt example

Show the Grid Bot with code `bot-code`.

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
