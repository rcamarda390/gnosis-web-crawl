---

### Description

Get daily performance chart data for a Signal Bot. Set `period` to `week`, `month` or `all time`; the default is `all time`. Each array item has `date` (`YYYY-MM-DD`), `maxOpenedPositions` (peak simultaneous positions), `lastOpenedPositions` (end-of-day positions), and `cumulativeProfitLossPercents` (sum of completed trade PnL percentages up to that day, in percentage points).

**Required permission:** `signal_bot:read`.

Prompt example

Show this month’s daily stats for Signal Bot `bot-code`.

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
    "period": {  
      "type": "string",  
      "enum": [  
        "week",  
        "month",  
        "all time"  
      ],  
      "description": "Chart period; defaults to all time."  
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
