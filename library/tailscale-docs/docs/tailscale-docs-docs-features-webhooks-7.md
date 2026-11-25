---
title: "Webhooks: Verifying an event signature"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/webhooks.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Webhooks: Verifying an event signature."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-webhooks.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-webhooks-6.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-webhooks-8.md
---

# Webhooks

> Source: https://tailscale.com/docs/features/webhooks.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Webhooks: Verifying an event signature.

## Verifying an event signature

You can verify whether an event was signed by the [webhook secret][ar-webhook-secret] that was shared between you and Tailscale. Note this doesn't necessarily mean that an event was sent from Tailscale. Rather, it means an event was sent from an entity that has knowledge of the secret shared between you and Tailscale.

An event sent from Tailscale contains a Tailscale-Webhook-Signature header. The Tailscale-Webhook-Signature header includes a timestamp and a signature:

```
Tailscale-Webhook-Signature:t=1663781880,v1=0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef
```

The timestamp, prefixed by t=, is the epoch time in seconds when the event occurred. The signature, prefixed by v1=, is a hash-based message authentication code (HMAC) using SHA-256. The only supported scheme for the signature is v1.

Most modern programming languages provide libraries for computing and comparing HMACs. The following flow describes how to verify a signature.

1. Parse the event timestamp and signature from the Tailscale-Webhook-Signature header.

   Using the , character as the separator, split the Tailscale-Webhook-Signature data into a list of elements. Then, using the = character, split each element to get two key-value pairs. The first key is t, with the event timestamp as its value. The second key is v1, with the event signature as its value.

2. Compare the event timestamp (the value for t) with the current time. For example, if your verification process acts on events as soon as they are received, and if the event time is more than 5 minutes prior to the current time, you might consider the event as a replay attack.

3. Create a string, string_to_sign, to sign by concatenating:

## Verifying an event signature (cont. 1)

   * The timestamp (the value of t) represented as a string.
   * The . character.
   * The decoded event request body. Note this is in the request itself, not in the Tailscale-Webhook-Signature header. The request body contains the encoded [events payload][ar-events-payload], you need to decode the request body for signing purposes.

4. Compute the signature of string_to_sign.

   Create an HMAC with the SHA256 hash function. Use your webhook secret for the signing key, and use string_to_sign as the message to sign.

5. Use an HMAC compare function to compare the signature in the Tailscale-Webhook-Signature header (the value of v1) with the signature you created in the previous step. If they are not identical, that indicates the event's payload was not signed by your webhook's secret, and the event should not be considered an event sent from Tailscale.
