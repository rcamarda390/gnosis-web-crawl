---

### Description

List Grid Bot webhook alert logs from the last three days, newest first. This action is available only for webhook Grid Bots. Opening logs marks the bot’s log notification as seen, as in the cabinet.

**Required permission:** `grid_bot:read`.

Prompt example

Show recent webhook logs of Grid Bot `bot-code`.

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
