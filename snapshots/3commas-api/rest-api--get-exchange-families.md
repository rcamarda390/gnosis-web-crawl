---





**Permissions:** None

**Weight:** 20

```
GET

## https://trade.3commas.io/open_api/exchanges/families
```

Retrieve supported exchange families, e.g. `BINANCE` for `BINANCE SPOT`, `BINANCE FUTURES` and `BINANCE DELIVERY`

## Request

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

Retrieve supported exchange families.

**Response Headers**

* application/json

* Schema
* Example (auto)

**Schema**

* Array [

string

**Example:** `BINANCE`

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
  url: 'https://trade.3commas.io/open_api/exchanges/families',  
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
