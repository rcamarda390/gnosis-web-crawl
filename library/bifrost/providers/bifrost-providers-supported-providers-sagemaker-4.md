---
title: "AWS SageMaker: Listing models"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/sagemaker.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use AWS SageMaker: Listing models."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-sagemaker.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-sagemaker-3.md
---

# AWS SageMaker

> Source: https://docs.getbifrost.ai/providers/supported-providers/sagemaker.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use AWS SageMaker: Listing models.

## Listing models

SageMaker has no models endpoint on /openai/v1. Instead, a list-models request calls ListEndpoints in each key's region and returns the InService endpoints, filtered by the key's models, blacklisted_models and aliases. Entries in the key's models allowlist are always returned, even when discovery cannot see them, so inference components you list explicitly show up too.

Discovery is skipped for a key with no region or with a bearer token, and it stops after 5,000 endpoints per key.

## Errors

SageMaker wraps container failures in a ModelError envelope with a CloudWatch link. Bifrost unwraps it and returns the container's own message and error type, for vLLM, SGLang and LMI error formats. LMI reports client errors as 424 or 500; when the wrapped error carries a 4xx code, Bifrost returns that status instead. Unrecognized envelopes keep SageMaker's original message.

## Next Steps

* [SageMaker passthrough](by-subject/bifrost/integrations/bifrost-integrations-passthrough.md) - Call InvokeEndpoint directly for non-OpenAI containers
* [Aliasing models](by-subject/bifrost/providers/bifrost-providers-aliasing-models.md) - Map friendly names to endpoint ids
* [AWS Bedrock](by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock.md) - AWS's managed model catalog
