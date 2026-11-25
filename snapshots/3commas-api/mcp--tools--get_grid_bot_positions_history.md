---

### Description

List historical Grid Bot position summaries, newest first. Use `page` and `limit` to navigate.

**Required permission:** `grid_bot:read`.

Prompt example

Show recent closed positions of Grid Bot `bot-code`.

### Input Schema

```
{  
  "type": "object",  
  "properties": {  
    "code": {  
      "type": "string",  
      "minLength": 1,  
      "description": "Code that identifies the bot, available in bot list results."  
    },  
    "page": {  
      "type": "integer",  
      "minimum": 1,  
      "description": "Page number."  
    },  
    "limit": {  
      "type": "integer",  
      "minimum": 1,  
      "maximum": 100,  
      "description": "Number of results per page."  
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
