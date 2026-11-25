---





**Permissions:** signal\_bot:write

**Weight:** 2

```
POST

## https://trade.3commas.io/open_api/signal_bots/:code/start
```

Start a disabled or exit-only Signal Bot. The cabinet checks ownership, subscription and active-bot limits. An already active bot cannot be started again.

## Request

### Path Parameters

**code** stringrequired

Signal Bot code returned by create or findMany.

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

Bot started.

* application/json

* Schema
* Example (auto)

**Schema**

**result**string

**Possible values:** [`active`]

  
  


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
  method: 'post',  
  maxBodyLength: Infinity,  
  url: 'https://trade.3commas.io/open_api/signal_bots/:code/start',  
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
