---
title: "Advanced Trade WebSocket Authentication"
category: general
audience: agent
tags: ["coinbase-advanced-trade"]
source_url: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/websocket/websocket-authentication
last_reviewed: 2026-11-25
verified_against: "docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25"
task: "Use Advanced Trade WebSocket Authentication."
relates_to:
  - by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-authentication-2.md
---

# Advanced Trade WebSocket Authentication

> Source: https://docs.cdp.coinbase.com/coinbase-app/advanced-trade-apis/websocket/websocket-authentication · Verified against: docs.cdp.coinbase.com Advanced Trade snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Advanced Trade WebSocket Authentication.

Authenticate to the Advanced Trade [WebSocket](by-subject/coinbase-advanced-trade/general/coinbase-advanced-trade-coinbase-app-advanced-trade-apis-websocket-websocket-endpoints.md) with a JWT from a [CDP API key](https://docs.cdp.coinbase.com/coinbase-app/authentication-authorization/api-key-authentication.md). Public channels do not need one.

## Making Requests

Use the code samples below to generate/export a JSON Web Token (JWT) and make an authenticated request.
> [!NOTE]
>
> WebSocket JWTs (vs those for REST API) are not built with a request method or request path.

## Generating a JWT

Regardless of which code snippet you use, follow these steps:
1. Replace key name and key secret with your key name and private key. key secret is a multi-line key and newlines must be preserved to properly parse the key. Do this on one line with \n escaped newlines, or with a multi-line string.
2. Run the generation script that prints the command export JWT=....
3. Run the generated command to save your JWT.
> [!WARNING]
>
> Your JWT expires after 2 minutes, after which all requests are unauthenticated.

## Code samples

The easiest way to generate a JWT is to use the built-in functions in our Python SDK as described below.
Otherwise, use the code samples below to generate/export a JWT and make an authenticated request.
> [tab] Python SDK
>
> 1. Install the SDK.
>
> ```
> pip3 install coinbase-advanced-py
> ```
>
> 2. In the console, run: python main.py (or whatever your file name is).
>
> 3. Set the JWT to that output, or export the JWT to the environment with export JWT=$(python main.py).
>
> ```python lines wrap theme={null}
> from coinbase import jwt_generator
>
> api_key = "organizations/{org_id}/apiKeys/{key_id}"
> api_secret = "-----BEGIN EC PRIVATE KEY-----\nYOUR PRIVATE KEY\n-----END EC PRIVATE KEY-----\n"
>
> def main():
> jwt_token = jwt_generator.build_ws_jwt(api_key, api_secret)
> print(f"export JWT={jwt_token}")
>
> if __name__ == "__main__":
> main()
>
> ```
> [tab] Python
>
> 1. Install dependencies PyJWT and cryptography.
> ```
> pip install PyJWT
> pip install cryptography
> ```
> 2. In the console, run: python main.py (or whatever your file name is).
> 3. Set JWT to that output, or export the JWT to the environment with export JWT=$(node main.py).
>
> ```python lines wrap theme={null}
> import jwt
> from cryptography.hazmat.primitives import serialization
> import time
> import secrets
>
> key_name = "organizations/{org_id}/apiKeys/{key_id}"
> key_secret = "-----BEGIN EC PRIVATE KEY-----\nYOUR PRIVATE KEY\n-----END EC PRIVATE KEY-----\n"
>
> def build_jwt():
> private_key_bytes = key_secret.encode('utf-8')
> private_key = serialization.load_pem_private_key(private_key_bytes, password=None)
>
> jwt_payload = {
> 'sub': key_name,
> 'iss': "cdp",
> 'nbf': int(time.time()),
> 'exp': int(time.time()) + 120,
> }
>
> jwt_token = jwt.encode(
> jwt_payload,
> private_key,
> algorithm='ES256',
> headers={'kid': key_name, 'nonce': secrets.token_hex()},
> )
>
> return jwt_token
>
> def main():
> jwt_token = build_jwt()
>
> print(f"export JWT={jwt_token}")
>
