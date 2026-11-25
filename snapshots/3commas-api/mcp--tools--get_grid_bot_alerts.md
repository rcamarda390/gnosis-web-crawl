---

### Description

**Based on:** /docs/rest-api/get-grid-bot-alerts

For a webhook Grid Bot, returns the external webhook URL and `startExample` and `stopExample` JSON bodies matching the cabinet Alerts panel. POST the chosen JSON body as `application/json` to `webhookUrl`. The tool only reads templates; it does not send the signal. Check bot logs and positions after sending.

**Required permission:** `grid_bot:read`.

Prompt example

Show the start and stop webhook messages for Grid Bot `bot-code`.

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
