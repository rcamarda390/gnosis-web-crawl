---

### Description

List historical position summaries for this Signal Bot, newest first. Use `page` and `limit` for more results.

**Required permission:** `signal_bot:read`.

Prompt example

Show the latest 20 closed positions of Signal Bot `bot-code`.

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
