---

### Description

List received signal logs, newest first. Each item has timestamps, message, comment and status. Opening logs marks the bot’s log notification as seen, as in the cabinet.

**Required permission:** `signal_bot:read`.

Prompt example

Show recent signal logs of Signal Bot `bot-code`.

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
