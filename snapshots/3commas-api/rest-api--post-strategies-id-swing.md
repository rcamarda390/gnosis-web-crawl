---





**Permissions:** strategy:write

**Weight:** 2

```
POST

## https://trade.3commas.io/open_api/strategies/:id/swing
```

Swing trading strategy.   
 Action can be applied only to `entered` FUTURE/SWAP strategies with no DCA settings.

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

* application/json

### Body**required**

Swing trade request data.

**clientId**string | nullnullable

Provided by user unique strategy identifier.

**Possible values:** `>= 32 characters` and `<= 64 characters`, Value must match regular expression `^[~=\-a-zA-Z0-9]+$`

**Example:** `mega-omega~client-id-1773735061000-2`

## Responses

* 202
* 400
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

**result** object

  
  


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
let data = JSON.stringify({  
  "clientId": "mega-omega~client-id-1773735061000-2"  
});  
  
let config = {  
  method: 'post',  
  maxBodyLength: Infinity,  
  url: 'https://trade.3commas.io/open_api/strategies/:id/swing',  
  headers: {   
    'Content-Type': 'application/json',   
    'Accept': 'application/json',   
    'X-API-Key': '<X-API-Key>',   
    'X-Signature': '<X-Signature>',   
    'X-Timestamp': '<X-Timestamp>'  
  },  
  data : data  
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
