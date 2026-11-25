---





**Permissions:** grid\_bot:read

**Weight:** 1

```
GET

## https://trade.3commas.io/open_api/grid_bots/:code
```

Get your Grid Bot with cabinet grid fields and status.

## Request

### Path Parameters

**code** stringrequired

Grid Bot code returned by create or findMany.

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

Grid Bot data.

* application/json

* Schema
* Example (auto)

**Schema**

**id**integer

**code**string

**name**string | nullnullable

**status**string

**Possible values:** [`awaiting_start_signal`, `active`, `stopped_with_unrealized`, `stopped`]

**exchange**object

**pair**object

**profiles**object[]

**property name\***any

Grid Bot fields returned by the cabinet grid serializer.

  
  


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
  url: 'https://trade.3commas.io/open_api/grid_bots/:code',  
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
