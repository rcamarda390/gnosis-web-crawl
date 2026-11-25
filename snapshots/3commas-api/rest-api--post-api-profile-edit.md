---





**Permissions:** api\_profile:write

**Weight:** 10

```
PATCH

## https://trade.3commas.io/open_api/api_profiles/:code/edit
```

Edit exchange API Profile.

## Request

### Path Parameters

**code** stringrequired

Master Profile API `code`

**Example:** `1234abcde`

### Header Parameters

**X-Recv-Window** string

How long in milliseconds the request remains valid. (Value range: [1; 60000]; Default: 10000)

**Example:** `20000`

* application/json

### Body**required**

Edit new exchange API Profile.

**api**string | nullnullable

Exchange API Profile Key

**Possible values:** `>= 2 characters` and `<= 896 characters`

**Default value:** `null`

**Example:** `my_api_key_2ddf5sf50c74878702ad1e711671`

**secret**string | nullnullable

Exchange API Profile Secret Key

**Possible values:** `>= 2 characters` and `<= 2048 characters`

**Default value:** `null`

**Example:** `my_secret_key_2ddf5sf50c74878702ad1e711671`

**name**string | nullnullable

API Profile name

**Possible values:** `>= 2 characters` and `<= 255 characters`, Value must match regular expression `^[a-zA-Z0-9_.-]+$`

**Default value:** `null`

**Example:** `My-Profile-name`

**exchangeFamily**string | nullnullable

Exchange Family. See Supported exchange families for available values.

**Possible values:** `non-empty` and `<= 255 characters`

**Default value:** `null`

**Example:** `BINANCE`

**marginMode**string

Exchange margin mode.

**Possible values:** [`cross`, `isolated`]

**Default value:** `cross`

**Example:** `cross`

**tradeMode**string

Trade mode.

**Possible values:** [`auto`, `one_way_mode`, `hedge_mode`]

**Default value:** `one_way_mode`

**Example:** `one_way_mode`

**password**string | nullnullable

API profile password for extra authentication.

**Possible values:** `>= 2 characters` and `<= 2048 characters`

**Default value:** `null`

**Example:** `my_password_123`

**applicationId**string | nullnullable

Application ID for extra authentication.

**Possible values:** `non-empty` and `<= 2048 characters`

**Default value:** `null`

**Example:** `my_application_id_123`

**paperTrading**boolean

Create API profile as Demo.

**Default value:** `false`

## Responses

* 200
* 400
* 401
* 403
* 404
* 405
* 429
* 500

API Profile successfully connected.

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
let data = JSON.stringify({  
  "api": "my_api_key_2ddf5sf50c74878702ad1e711671",  
  "secret": "my_secret_key_2ddf5sf50c74878702ad1e711671",  
  "name": "My-Profile-name",  
  "exchangeFamily": "BINANCE",  
  "marginMode": "cross",  
  "tradeMode": "one_way_mode",  
  "password": "my_password_123",  
  "applicationId": "my_application_id_123",  
  "paperTrading": false  
});  
  
let config = {  
  method: 'patch',  
  maxBodyLength: Infinity,  
  url: 'https://trade.3commas.io/open_api/api_profiles/:code/edit',  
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
