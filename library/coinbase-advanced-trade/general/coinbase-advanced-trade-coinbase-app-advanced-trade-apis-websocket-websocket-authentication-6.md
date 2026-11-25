---
title: "Advanced Trade WebSocket Authentication: Code samples (cont. 9)"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/websocket/websocket-authentication
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Advanced Trade WebSocket Authentication: Code samples (cont. 9)."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-authentication.md
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-authentication-5.md
---

# Advanced Trade WebSocket Authentication

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/websocket/websocket-authentication · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Advanced Trade WebSocket Authentication: Code samples (cont. 9).

## Code samples (cont. 9)

> ```ruby lines wrap theme={null}
> require 'jwt'
> require 'openssl'
> require 'time'
> require 'securerandom'
>
> Key_name = "organizations/{org_id}/apiKeys/{key_id}"
> Key_secret = "-----BEGIN EC PRIVATE KEY-----\nYOUR PRIVATE KEY\n-----END EC PRIVATE KEY-----\n"
>
> def build_jwt()
> header = {
> typ: 'JWT',
> kid: Key_name,
> nonce: SecureRandom.hex(16)
> }
>
> claims = {
> sub: Key_name,
> iss: 'cdp',
> aud: ['cdp_service'],
> nbf: Time.now.to_i,
> exp: Time.now.to_i + 120, # Expiration time: 2 minute from now.
> }
>
> private_key = OpenSSL::PKey::read(Key_secret)
> JWT.encode(claims, private_key, 'ES256', header)
> end
>
>
> token = build_jwt()
> puts token
> ```

## Sending Messages without API Keys

### Subscribing
```json lines wrap theme={null}
// Request
// Subscribe to ETH-USD and ETH-EUR with the level2 channel
{
"type": "subscribe",
"product_ids": [
"ETH-USD",
"ETH-EUR"
],
"channel": "level2"
}
```
### Unsubscribing
```json lines wrap theme={null}
// Request
{
"type": "unsubscribe",
"product_ids": [
"ETH-USD",
"ETH-EUR"
],
"channel": "level2"
}
```
Sequence numbers and how to handle gaps are on the [WebSocket Overview](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-overview.md).
\*\*See Also:\*\*
\* [WebSocket Endpoints](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-endpoints.md)
