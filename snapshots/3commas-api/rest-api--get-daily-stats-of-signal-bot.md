---





**Permissions:** signal\_bot:read

**Weight:** 5

```
GET

## https://trade.3commas.io/open_api/signal_bots/:code/stats
```

Get the daily performance chart data for this Signal Bot. period is week, month or all time; it defaults to all time. This uses the cabinet stats calculation and checks that the bot belongs to you.

## Request

### Path Parameters

**code** stringrequired

Signal Bot code returned by create or findMany.

### Query Parameters

**period** string

**Possible values:** [`week`, `month`, `all time`]

**Default value:** `all time`

### Header Parameters

**X-Recv-Window** string

How long in milliseconds the request remains valid. (Value range: [1; 60000]; Default: 10000)

**Example:** `20000`

## Responses

* 200
* 401
* 405
* 429
* 500

Get the daily performance chart data for this Signal Bot. period is week, month or all time; it defaults to all time. This uses the cabinet stats calculation and checks that the bot belongs to you.

* application/json

* Schema
* Example (auto)

**Schema**

* Array [

**date**string | nullnullablerequired

Trading day as YYYY-MM-DD.

**maxOpenedPositions**integerrequired

Highest number of simultaneous open positions that day.

**lastOpenedPositions**integerrequired

Open positions at the end of the day.

**cumulativeProfitLossPercents**numberrequired

Cumulative sum of completed trade PnL percentages up to this day; percentage points, not a fraction.

* ]

  
  


---

#### Authorization: X-API-Key

```
name: X-API-Keytype: apiKeyin: headerdescription: HMAC authentication API Keyexample: your_api_key
```

```
name: X-Signaturetype: apiKeyin: headerdescription: HMAC authentication Secret Keyexample: your_secret_key
```

```
name: X-Timestamptype: apiKeyin: headerdescription: HMAC authentication UNIX Timestamp in millisecondsexample: unix_timestamp_in_milliseconds
```

* nodejs
* php
* rust
* python

* AXIOS
* NATIVE
* REQUEST
* UNIREST

```
const axios = require('axios');  
  
let config = {  
  method: 'get',  
  maxBodyLength: Infinity,  
  url: 'https://trade.3commas.io/open_api/signal_bots/:code/stats',  
  headers: {   
    'Accept': 'application/json',   
    'X-API-Key': '<X-API-Key>',   
    'X-Signature': '<X-Signature>',   
    'X-Timestamp': '<X-Timestamp>'  
  }  
};  
  
axios.request(config)  
.then((response) => {  
  console.log(JSON.stringify(response.data));  
})  
.catch((error) => {  
  console.log(error);  
});
```

ResponseClear

Click the <code>Send API Request</code> button above and see the response here!
