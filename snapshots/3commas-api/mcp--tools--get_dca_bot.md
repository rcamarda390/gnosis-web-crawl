---

### Description

**Based on:** /docs/rest-api/get-dca-bot

Get a DCA Bot by its code. This tool returns cabinet grid data, not a complete editable settings payload. This tool runs on 3Commas.

**Required permission:** `dca_bot:read`.

Prompt example

Show the DCA Bot with code `bot-code`.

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
