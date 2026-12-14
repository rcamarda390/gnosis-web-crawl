---
title: "Troubleshooting: 400 before the call is sent"
category: relays
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/relays/troubleshooting.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Troubleshooting: 400 before the call is sent."
relates_to:
  - by-subject/bifrost/relays/bifrost-relays-troubleshooting.md
  - by-subject/bifrost/relays/bifrost-relays-troubleshooting-3.md
---

# Troubleshooting

> Source: https://docs.getbifrost.ai/relays/troubleshooting.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Troubleshooting: 400 before the call is sent.

## 400 before the call is sent

Bifrost refuses these before contacting the API, so nothing is charged.

| Message | Why | Fix |
| - | - | - |
| this route bills on Text in the request body, which must be JSON | The route reads units from the request at a path, and the body is not JSON. | Send JSON, or price by the whole body (body_bytes or body_chars). |
| the request body names Text with different letter case; use the exact key so the billed quantity can be read | The body says text but Units Path says Text. | Use the key exactly as written in Units Path. |
| the request body names a key more than once (case-insensitively) ... | The body repeats a key, so the amount to charge is unclear. | Send each key once. |
| relay request body must carry the model key at most once (model) | The body repeats the key set as Model Path. | Send it once. |
| header X-Amz-Target is set under two spellings; send it once | The same header was sent twice with different capitalization. | Send it once. |
| query string cannot be parsed: a ; separator is ambiguous under query auth | The relay signs in with a query parameter, and the URL uses ; between parameters. | Use & between query parameters. |

## The API returns an error

When the call reached the API, its status and body are passed back to you unchanged, and the call has a row in Relay Logs. Calls with a 4xx or 5xx reply are not charged.

## 401 or 403 from the API

Why: the API did not accept the relay's credential.

Fix:

* Check the key on the relay's Authentication tab. A key written as env.VAR_NAME is read when Bifrost starts, so make sure that variable is set.
* Check the method. An API that wants X-Api-Key: <key> needs Custom header, not Bearer token. Some APIs also need a Value Prefix, such as Token .
* Remember that the caller's own Authorization header never reaches the API. Only the relay's credential is sent.

## AWS returns a signature error

Why: the signature does not match what AWS expects.

Fix:

* AWS Service must be the signing name (textract, translate, comprehend), not the product name.
* Region must be the region in the base URL. https://translate.us-east-1.amazonaws.com needs us-east-1.
* With IAM Role (Inherited), the machine running Bifrost must have AWS credentials allowed to call that service.

## The API says the path is wrong (404)

Why: the caller's path is added to the end of the base URL. If the base URL already ends in /v1 and the caller also sends /v1/search, the API receives /v1/v1/search.

Fix: put the shared prefix in one place only: either in the base URL or in the routes and calls, not both.

## A header the caller sent is missing

Why: Bifrost removes some caller headers on purpose:

* credentials (Authorization, x-api-key and similar)
* any header the relay also sets under Extra Headers, since the relay's value wins
* under AWS SigV4, every X-Amz-* header except X-Amz-Target
* any header the global [header filter](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client.md) leaves out: once its allowlist has entries, only matching headers are forwarded, and denylist matches are always dropped

Fix: if the API needs a fixed value, add it under [Extra headers](by-subject/bifrost/relays/bifrost-relays-configuration.md). If it needs a per-caller value, use a header name Bifrost does not remove, and add it to the header filter allowlist if one is set.
