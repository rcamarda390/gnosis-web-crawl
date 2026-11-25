---



Signal Bot fields returned by the cabinet bot serializer. Entry and exit settings depend on its alert format.

**id**integer

**code**string

**signalCode**string

Webhook signal code. Keep it secret.

**name**string | nullnullable

**time**string

**status**string

**Possible values:** [`active`, `exit_only`, `disabled`]

**exchanges**object

**property name\***any

Signal Bot fields returned by the cabinet bot serializer. Entry and exit settings depend on its alert format.

  
  


---

SignalBot — REST API

```
{  
  "id": 0,  
  "code": "string",  
  "signalCode": "string",  
  "name": "string",  
  "time": "string",  
  "status": "active",  
  "exchanges": {}  
}
```
