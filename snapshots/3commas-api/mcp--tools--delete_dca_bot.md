---

### Description

**Based on:** /docs/rest-api/delete-dca-bot

Delete a stopped DCA Bot by code. Confirm the deletion with the user first. This tool runs on 3Commas.

**Required permission:** `dca_bot:write`.

Prompt example

Delete my stopped DCA Bot with code `bot-code`.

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
