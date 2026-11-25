---

### Description

List historical DCA Bot position summaries, newest first. Use `page` and `limit` to navigate.

**Required permission:** `dca_bot:read`.

Prompt example

Show the latest closed positions of DCA Bot `bot-code`.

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
