---
title: "Retries & Fallbacks: How failures are classified"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/retries-and-fallbacks.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Retries & Fallbacks: How failures are classified."
relates_to:
  - by-subject/bifrost/features/bifrost-features-retries-and-fallbacks.md
  - by-subject/bifrost/features/bifrost-features-retries-and-fallbacks-3.md
---

# Retries & Fallbacks

> Source: https://docs.getbifrost.ai/features/retries-and-fallbacks.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Retries & Fallbacks: How failures are classified.

## How failures are classified

Every failed attempt gets a failure_class, recorded on the attempt_trail (see [Built-in Observability](by-subject/bifrost/features/bifrost-features-observability-default.md)) with the raw status_code. Where a provider exposes its own error code, type or exception name, the class is read from that rather than from the status, and from the message where it exposes nothing else, because providers disagree on which status carries which fact: Gemini rejects a bad key with a 400, Bedrock reports a retired model as a 400 ValidationException or a 404 ResourceNotFoundException, Anthropic reports an empty credit balance as a 400 invalid_request_error, OpenAI reports one as a 429. A status alone decides only what it has always decided for the retry loop: 401, 402, 403, 429 and the transient 5xx set. A 401 or 403 marks the key dead whatever its body says, and a transient 5xx stays a same-key retry unless its body carries rate-limit wording, exactly as before. A provider with no keys to rotate (a keyless custom provider) keeps the same-key retries these statuses have always earned.

## How failures are classified (cont. 1)

| failure_class | Meaning | Retry | Key rotation |
| - | - | - | - |
| credential | The key itself was rejected: 401 from any provider, invalid_api_key, Anthropic authentication_error, Gemini 400 INVALID_ARGUMENT "API key not valid" or "API key expired", Bedrock's UnrecognizedClientException / InvalidSignatureException / ExpiredTokenException and its AccessDeniedException about the API key, Groq's organization_restricted, or a bare 403 | Yes | Permanent, no backoff |
| quota | The account is out of credit or over a spend cap: 402, OpenAI insufficient_quota (a 429), Anthropic "credit balance is too low" or "API usage limits" (a 400) or "spend limit" (a 429), Gemini "prepayment credits are depleted" or "spending cap" (a 429), Vertex "requires billing to be enabled" (a 403), OpenRouter "Key limit exceeded" (a 403), Groq blocked_api_access | Yes | Permanent, no backoff |
| model_access | This key cannot reach the model: OpenAI/Groq model_not_found (a 404, or a 403 when the project lacks access), Azure DeploymentNotFound, Groq model_permission_blocked_* and model_terms_required, Mistral unknown_model / invalid_model / model_not_found, Anthropic permission_error or not_found_error naming a model, Bedrock AccessDeniedException, ResourceNotFoundException, or a ValidationException about the model id or on-demand throughput, Gemini/Vertex NOT_FOUND, PERMISSION_DENIED or FAILED_PRECONDITION naming a model resource, OpenRouter "No endpoints found", a Cohere 404 naming the model | Yes | Permanent, no backoff |
| model_gone | The provider retired the model: Groq model_decommissioned, Azure ServiceModelDeprecating or a 410, or a model error saying deprecated, decommissioned, retired, end of life, no longer available or removed | Yes | Permanent, no backoff |
