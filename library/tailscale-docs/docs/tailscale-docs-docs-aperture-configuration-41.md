---
title: "Aperture configuration reference: Quota enforcement"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: Quota enforcement."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-40.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-42.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: Quota enforcement.

## Quota enforcement

Aperture enforces quotas at request time by checking all referenced buckets before forwarding a request to the provider.

### What happens when a request exceeds a quota

When a request would exceed any of its quota buckets, Aperture:

1. Rejects the request with HTTP status 429 (Too Many Requests).
2. Sets a Retry-After header with the estimated seconds until enough budget refills.
3. Formats the error to match the provider's native error format.
4. Logs a warning with the bucket detail, login name, and model.

The following table describes the provider-specific error formats:

| Provider                                      | Error format                                                                          |
| :-------------------------------------------- | :------------------------------------------------------------------------------------ |
| Anthropic                                     | {"type":"error","error":{"type":"rate_limit_error","message":"..."}}                |
| OpenAI                                        | {"error":{"message":"...","type":"insufficient_quota","code":"insufficient_quota"}} |
| Bedrock                                       | {"message":"..."} with x-amzn-ErrorType: ThrottlingException                      |
| Gemini API / Gemini Enterprise Agent Platform | {"error":{"code":429,"message":"...","status":"RESOURCE_EXHAUSTED"}}                |

### How clients observe enforcement

When Aperture blocks a request for exceeding a quota, the client receives an HTTP 429 response. The blocked request also appears on the Logs page at /admin/logs with a 429 status.

## Validation

Aperture validates configuration before saving it through the API or the admin dashboard. Both errors and warnings block the save. Correct the reported problems and save again.

Use POST /aperture/config:validate to check a configuration before saving. Warnings set Valid: false, matching save behavior. The admin lockout check applies only when saving and prevents you from removing your own admin access.

The following table lists validation errors and warnings.

## Validation (cont. 1)

| Condition                                                                              | Message                                                                                                                                                                  | Severity |
| -------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------- |
| No providers or MCP servers                                                            | no providers or mcp servers defined; users will not be able to access any models                                                                                       | Warning  |
| Provider missing baseurl                                                             | provider {id} has no baseurl configured                                                                                                                                | Warning  |
| Invalid authorization type                                                           | provider {id} has invalid authorization type: {type}                                                                                                                   | Warning  |
| Unresolved environment variable                                                        | unsubstituted macros: [var_name]                                                                                                                                       | Error    |
| Invalid JSON or HUJSON syntax                                                          | Parse error details                                                                                                                                                      | Error    |
