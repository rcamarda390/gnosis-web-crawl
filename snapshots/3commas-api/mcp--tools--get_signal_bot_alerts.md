---

### Description

**Based on:** /docs/rest-api/get-signal-bot-alerts

Returns this bot's external webhook URL, action codes, and JSON examples matching the cabinet Alerts panel. For `message`, POST an action code as `text/plain`. For `base_json` or `advanced_json`, POST an example JSON body as `application/json`, choosing the code for the action you want. For `trading_view_strategy`, use `strategyTemplate` with TradingView placeholders. The tool only reads templates; it does not send the signal. A webhook response acknowledges receipt, not an exchange fill; check bot logs and positions.

**Required permission:** `signal_bot:read`.

Prompt example

Show the webhook URL and entry alert for Signal Bot `bot-code`.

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
