---
title: "Create a relay: Authentication (cont. 3)"
category: relays
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/relays/configuration.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Create a relay: Authentication (cont. 3)."
relates_to:
  - by-subject/bifrost/relays/bifrost-relays-configuration.md
  - by-subject/bifrost/relays/bifrost-relays-configuration-2.md
  - by-subject/bifrost/relays/bifrost-relays-configuration-4.md
---

# Create a relay

> Source: https://docs.getbifrost.ai/relays/configuration.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Create a relay: Authentication (cont. 3).

## Authentication (cont. 3)

> [tab] AWS SigV4
>
> For AWS APIs such as Textract, Translate or Comprehend. Bifrost signs each call with AWS Signature Version 4.
>
> AWS SigV4 settings with the AWS service, explicit credentials and region
>
> * AWS Service is the AWS signing name, such as translate or textract.
> * Region is the region of the base URL, such as us-east-1.
> * Authentication Method picks where the AWS keys come from:
>   * IAM Role (Inherited) uses the credentials of the machine Bifrost runs on (an instance role, IRSA, or AWS environment variables). No keys are stored.
>   * Explicit Credentials uses the Access Key and Secret Key you enter, plus an optional Session Token.
> * Assume Role ARN and External ID are optional. When set, Bifrost assumes that role before signing.
>
> An Amazon Translate relay with explicit keys, in config.json:
>
> ```json theme={null}
> {
>   "name": "translate",
>   "base_url": "https://translate.us-east-1.amazonaws.com",
>   "auth": { "type": "aws_sigv4", "aws": { "service": "translate" } },
>   "credential": {
>     "aws": {
>       "access_key": "env.AWS_ACCESS_KEY_ID",
>       "secret_key": "env.AWS_SECRET_ACCESS_KEY",
>       "region": "us-east-1"
>     }
>   }
> }
> ```
>
> Leave out access_key and secret_key to use the IAM role. role_arn, external_id and session_name assume a role; session_token adds a temporary credential.
>
> Because Bifrost signs the call itself, any signature headers the caller sends are removed. Of the caller's X-Amz-* headers, only X-Amz-Target is forwarded, because AWS uses it to name the operation.

> [tab] No authentication
>
> For APIs that need no credential, such as an internal service on a private network. Bifrost adds nothing, and still removes any credential the caller sends.
>
> ```json theme={null}
> {
>   "name": "internal-tools",
>   "base_url": "https://tools.internal.example.com",
>   "auth": { "type": "none" }
> }
> ```

In Helm, every example above goes under bifrost.relays with the same fields.

## Extra headers

Extra Headers on the Advanced tab are added to every call the relay sends. Use them for headers the API always needs, such as an account ID, an API version or a second key.

The Advanced tab with the Extra Headers table highlighted

In config.json, this adds a team name and a second account key (read from an environment variable) to every call:

```json theme={null}
{
  "extra_headers": {
    "X-Team": "research",
    "X-Account-Key": "env.ACCOUNT_KEY"
  }
}
```

* If a caller sends a header with the same name, directly or as an x-bf-eh-* header, the caller's copy is removed and yours is used. Routes, status checks and Relay Logs all see your value, since that is what reaches the API. In Relay Logs, a value read from an environment variable or vault shows as a hidden placeholder, never the value itself. Bifrost's own [job status checks](by-subject/bifrost/relays/bifrost-relays-async-jobs.md) are the one exception: their configured headers, such as the operation and the job id, go over yours.
* Each header name may appear once. X-Team and x-team together are refused.
* Values of headers that carry credentials are masked in the dashboard and API.
