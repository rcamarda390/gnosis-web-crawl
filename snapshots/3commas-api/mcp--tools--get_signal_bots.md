---

### Description

**Based on:** /docs/rest-api/get-signal-bots

List your Signal Bots. Results are paginated; use the returned bot code for other tools. This tool runs on 3Commas.

**Required permission:** `signal_bot:read`.

Prompt example

List my Signal Bots.

### Input Schema

```
{  
  "type": "object",  
  "properties": {  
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
  "additionalProperties": false  
}
```

* Description
* Input Schema
