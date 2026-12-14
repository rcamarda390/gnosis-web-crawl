---
title: "Passthrough: SageMaker Passthrough"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/passthrough.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Passthrough: SageMaker Passthrough."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-passthrough.md
  - by-subject/bifrost/integrations/bifrost-integrations-passthrough-2.md
  - by-subject/bifrost/integrations/bifrost-integrations-passthrough-4.md
---

# Passthrough

> Source: https://docs.getbifrost.ai/integrations/passthrough.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Passthrough: SageMaker Passthrough.

## SageMaker Passthrough

* Uses sagemaker as the default provider.

* Covers containers the [SageMaker provider](by-subject/bifrost/providers/bifrost-providers-supported-providers-sagemaker.md) has no native route for, such as TEI, LMI's native format and custom images. The request body and the response are whatever the container defines.

* Not a general AWS proxy. Only these two operations are forwarded. Any other method, path or malformed name is refused with a 400 before anything reaches AWS:

  | Operation | Method and path (after /sagemaker_passthrough) |
  | - | - |
  | InvokeEndpoint | POST /endpoints/{endpoint}[/inference-components/{component}]/invocations |
  | InvokeEndpointWithResponseStream | POST /endpoints/{endpoint}[/inference-components/{component}]/invocations-response-stream |

* Endpoint and component names follow SageMaker's naming rules (up to 63 letters, digits and hyphens, starting and ending with a letter or digit). The inference component is sent to AWS in the X-Amzn-SageMaker-Inference-Component header, since /invocations has no inference-component path form.

* The endpoint in the path is the model. Bifrost uses {endpoint} (or {endpoint}/{component}) for key selection, governance and logs, in the same shape as a [SageMaker model id](by-subject/bifrost/providers/bifrost-providers-supported-providers-sagemaker.md) without the region prefix. Key models lists and virtual-key model restrictions apply to it. A model field in the body is the container's own served name and is never used for routing.

* The runtime host comes from the key's region (or its endpoints.runtime override). Requests are always SigV4-signed with the key's AWS credentials. A key that holds only a bearer token is refused with a 400, so select a key with an access key and secret key, a role, or inherited credentials (for example with x-bf-api-key).

## SageMaker Passthrough (cont. 1)

* Only these client headers are forwarded: Content-Type, Accept, and the SageMaker headers X-Amzn-SageMaker-Custom-Attributes, -Target-Model, -Target-Variant, -Target-Container-Hostname, -Inference-Id, -Enable-Explanations and -Session-Id. Authorization, Host and every other x-amz-* header are dropped.

* The container's status code, headers and body come back unchanged, including non-2xx container errors.

* Streaming: Bifrost unpacks AWS's event-stream framing and relays only the payload bytes, so the container's own format (SSE, JSON lines, and so on) reaches any HTTP client unchanged. X-Amzn-SageMaker-Content-Type is returned as the response Content-Type. A ModelStreamError or InternalStreamFailure ends the stream with an error, and a non-200 answer from SageMaker is returned as plain JSON. Token usage is not parsed, because the payload format is unknown to Bifrost.
