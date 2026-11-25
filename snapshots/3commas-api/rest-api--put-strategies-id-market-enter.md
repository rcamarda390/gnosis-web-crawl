---





**Permissions:** strategy:write

**Weight:** 2

```
PUT

## https://trade.3commas.io/open_api/strategies/:id/market_enter
```

Market Enter trading strategy.   
 Action can be applied only to `new` LIMIT strategies with `opened` entry orders.

## Request

### Path Parameters

**id** stringrequired

Strategy `id` or `clientId`.

**Examples:**

+ Example 1
+ Example 2

**Example:** `69b90c95d669b08f54756bd1`

### Header Parameters

**X-Recv-Window** string

How long in milliseconds the request remains valid. (Value range: [1; 60000]; Default: 10000)

**Example:** `20000`

## Responses

* 202
* 401
* 404
* 405
* 429
* 500

Action accepted and triggered.

**Response Headers**

* application/json

* Schema
* Example (auto)

**Schema**

**object**object

**Example:** `{"code":202,"result":{"info":"Strategy 'Market Enter' triggered"}}`

  
  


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
  method: 'put',  
  maxBodyLength: Infinity,  
  url: 'https://trade.3commas.io/open_api/strategies/:id/market_enter',  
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
