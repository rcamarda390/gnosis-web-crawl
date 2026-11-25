---
title: "3commas-api rest-api--auth"
category: general
audience: agent
tags: ["3commas-api"]
source_url: https://trade.3commas.io/docs/rest-api/auth
last_reviewed: 2026-11-25
verified_against: "trade.3commas.io/docs snapshot 2026-11-25"
task: "Use 3commas-api rest-api--auth."
relates_to:
  - by-subject/3commas-api/general/3commas-api-rest-api-auth-2.md
---

# 3commas-api rest-api--auth

> Source: https://trade.3commas.io/docs/rest-api/auth · Verified against: trade.3commas.io/docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use 3commas-api rest-api--auth.

Private API endpoints require authentication using HMAC SHA256 signatures generated with your API Secret.

The authentication ensures:

* Request integrity
* Request authenticity
* Protection against replay attacks

## Authentication Flow

Every authenticated request follows this process:

1. Generate a timestamp
2. Build the payload string
3. Generate HMAC SHA256 signature
4. Base64 encode the signature
5. Send request with required headers
6. Server validates signature

## Required Headers

All private endpoints require these headers:

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Header Required Description|  |  |  |  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | | X-API-Key Yes Your cabinet generated API key|  |  |  |  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | --- | --- | --- | | X-Signature Yes Base64 encoded HMAC SHA256 signature|  |  |  |  |  |  | | --- | --- | --- | --- | --- | --- | | X-Timestamp Yes Request timestamp in milliseconds|  |  |  | | --- | --- | --- | | X-Recv-Window No Maximum allowed request age in ms | | | | | | | | | | | | | | |

## Step 1 — Generate Timestamp

Timestamp must be UNIX time in milliseconds.

Example:

```
1770990729000
```

Example (Javascript):

```
const timestamp = Date.now().toString()
```

## Step 2 — Build Payload

Payload format:

```
HTTP_METHOD + "\n" +
PATH + "\n" +
TIMESTAMP + "\n" +
RECV_WINDOW + "\n" +
BODY
```

Important rules:

* Method must be uppercase
* Path must include query parameters
* New lines must be preserved
* Body must match request exactly
* Empty body must be empty string

## Payload Examples

### GET example

Request:

```
GET /open_api/api_profiles?exchanges=BINANCE,KRAKEN
```

Payload:

```
GET
/open_api/api_profiles?exchanges=BINANCE,KRAKEN
1770990729000
60000
```

Note

GET requests have empty body.

### POST example

Request:

```
POST /open_api/position
```

Body:

```
{
  "key":"value",
  "key1":"value1"
}
```

Payload:

```
POST
/open_api/position
1770990729000
60000
{"key":"value","key1":"value1"}
```

Important

Body must match serialized JSON exactly.

## Step 3 — Generate Signature

Signature formula:

```
Base64(HMAC_SHA256(Secret, Payload))
```

## Step 4 — Add Headers

Example headers:

```
X-API-Key: your_api_key
X-Signature: generated_signature
X-Timestamp: 1770990729000
X-Recv-Window: 60000
```
