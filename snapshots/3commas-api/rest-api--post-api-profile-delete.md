---





**Permissions:** api\_profile:write

**Weight:** 1

```
DELETE

## https://trade.3commas.io/open_api/api_profiles/:code/delete
```

Delete exchange API Profile.

## Request

### Path Parameters

**code** stringrequired

Master Profile API `code`

**Example:** `1234abcde`

### Header Parameters

**X-Recv-Window** string

How long in milliseconds the request remains valid. (Value range: [1; 60000]; Default: 10000)

**Example:** `20000`

## Responses

* 200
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

**code**string

**Example:** `200`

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
  
let config = {  
  method: 'delete',  
  maxBodyLength: Infinity,  
  url: 'https://trade.3commas.io/open_api/api_profiles/:code/delete',  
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
