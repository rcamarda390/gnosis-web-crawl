---
title: "Aperture configuration reference: Hook grants (cont. 18)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: Hook grants (cont. 18)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-25.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-27.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: Hook grants (cont. 18).

## Hook grants (cont. 18)

If a hook modifies the request and a later hook blocks it, Aperture does not forward the modified request to the provider. The blocking hook receives the modified body. To let a blocking hook decide before other hooks modify the body, give it a higher preference so it runs first. A pre_request block doesn't reach pre_response hooks.

Failure handling: When a synchronous hook fails (unreachable, timed out, non-2xx response, or unparseable body), the fail_policy on the hook definition controls what happens. fail_open proceeds to the next hook in the chain. fail_closed blocks the request or response with HTTP 503 and no subsequent hooks run. To return the failure as a normal answer instead, set fail_response to "message". For a pre_response hook, the provider call has already happened and is billed. A response that Aperture can't inspect also follows the fail policy. Examples include a response with more than one choice (OpenAI n or Gemini candidateCount greater than 1) and a stream format that Aperture doesn't read: with a fail_closed hook in scope, the client receives 503, and otherwise the response passes unchecked. Asynchronous hooks always fail open: if the hook errors, the request still proceeds.

## exporters

The exporters section configures periodic export of LLM session logs to external storage. Aperture supports exporting to S3-compatible storage, such as Amazon S3 and Google Cloud Storage. For step-by-step setup, refer to [export usage data to S3][docs-aperture-export-s3].

The following example shows the exporters configuration:

```json
{
  "exporters": {
    "s3": {
      "endpoint": "https://your-s3-compatible-endpoint.url",
      "bucket_name": "aperture-exports",
      "region": "us-east-1",
      "prefix": "prod",
      "access_key_id": "<aws-access-key-id>",
      "access_secret": "<aws-secret-access-key>",
      "every": 3600,
      "limit": 1000
    }
  }
}
```

Setting bucket_name to a non-empty value enables the S3 exporter. Each S3 exporter configuration accepts the following fields:

## exporters (cont. 1)

| Field           | Type   | Required    | Default       | Description                                                                                                                                              |
| --------------- | ------ | ----------- | ------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- |
| endpoint      | string | No          | ""          | HTTP endpoint for an S3-compatible API. Required for non-AWS services such as GCS. Omit for Amazon S3, where Aperture infers the endpoint from region. |
| bucket_name   | string | Conditional | null        | Name of the S3 bucket to upload exports to. Setting this field to a non-empty value enables the S3 exporter.                                             |
| region        | string | No          | "us-east-1" | AWS region for the bucket. Required even for non-AWS endpoints because the AWS SDK validates this field.                                                 |
| prefix        | string | No          | ""          | Path prefix for new S3 objects. Must not end with /.                                                                                                   |
| access_key_id | string | Conditional | null        | AWS access key ID used to authenticate. Required and must be non-empty when bucket_name is set and static credentials are used.                        |
| access_secret | string | Conditional | null        | Secret key used with access_key_id to authenticate. Required and must be non-empty when access_key_id is set.                                        |
| every         | int    | No          | 3600        | Number of seconds to wait after the last export before starting another. Default is one hour.                                                            |
