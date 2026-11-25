---
title: "Overview: Provider Capabilities"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Overview: Provider Capabilities."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-12.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-14.md
---

# Overview

> Source: https://docs.getbifrost.ai/enterprise/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Overview: Provider Capabilities.

## Provider Capabilities

Bifrost-managed providers cover deterministic local checks and natural-language policies:

| Provider | Evaluation | Decisions | Additional provider cost | Best for |
| - | - | - | - | - |
| [Secrets Detection](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-secrets-detection.md) | Local Gitleaks rules | Detect, block, or redact | No | Credentials, tokens, and private keys |
| [Custom Regex](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-custom-regex.md) | Local RE2 patterns | Detect, block, or redact | No | Known patterns, identifiers, and PII templates |
| [Prompt Guardrails](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-prompt-guardrails.md) | Configured Bifrost LLM judge | Allow or block | Yes | Semantic, organization-specific policies |

See [Guardrail Redaction](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-redaction.md) for Bifrost-managed redaction modes. Third-party guardrail providers offer the following capabilities:

## Provider Capabilities (cont. 1)

| Capability | AWS Bedrock | Azure Content Safety | Google Model Armor | CrowdStrike AIDR | Gray Swan | Patronus AI | Check Point's AI Agent Security | Repello Argus | Azure AI Language PII | Presidio |
| - | - | - | - | - | - | - | - | - | - | - |
| PII Detection | Yes | No | Yes | Policy-dependent | No | Yes | Yes | Yes | Yes | Yes |
| Content Filtering | Yes | Yes | Yes | Policy-dependent | Yes | Yes | Yes | Yes | No | No |
| Prompt Injection | Yes | Yes | Yes | Policy-dependent | Yes | Yes | Yes | Yes | No | No |
| Hallucination Detection | No | No | No | No | No | Yes | No | No | No | No |
| Toxicity Screening | Yes | Yes | Yes | Policy-dependent | Yes | Yes | Policy-dependent | Yes | No | No |
| Custom Policies | Yes | Yes | Yes | Policy-dependent | Yes | Yes | Yes | Yes | Category filters | Entity filters |
| Custom Natural Language Rules | No | No | No | No | Yes | No | No | No | No | No |
| Image Support | Yes | No | No | No | No | No | No | No | No | No |
| IPI Detection | No | Yes | Yes | Policy-dependent | Yes | No | Policy-dependent | Policy-dependent | No | No |
| Mutation Detection | No | No | No | No | Yes | No | No | No | No | No |
| Bifrost-managed Redaction | No | No | No | No | No | No | Yes | No | Yes | Yes |
| Provider-managed Transformation | Yes | No | Yes | Policy-dependent | No | No | No | No | No | No |

> [!NOTE]
>
> CrowdStrike AIDR capabilities depend on the AIDR policy and detectors configured in CrowdStrike. Bifrost sends the request to AIDR, then enforces the returned blocked or transformed decision.

> [!WARNING]
>
> Do not configure provider-managed transformations and Bifrost-managed redaction to rewrite the same input or output phase. Bifrost fails closed when a phase produces both provider-managed transformed text and Bifrost-managed redaction findings, because there is no safe unambiguous way to merge two rewritten outputs. Detection-only and blocking guardrails can still run alongside redaction.

## Best Practices

Profile Organization:

* Create separate profiles for different use cases (PII, content filtering, etc.)
* Use descriptive policy names that indicate the profile's purpose
* Keep credentials secure using environment variables

Performance Considerations:

* Enable only the profiles you need to minimize latency
* Use sampling rates on rules for high-traffic endpoints
* Set appropriate timeouts to prevent slow requests
* Account for the extra model latency and token cost of each Prompt Guardrails judge call
* Test Prompt Guardrails policies with representative allow, block, ambiguous, and adversarial examples before production use

Security:

* Store API keys and credentials in environment variables or secrets managers
* Regularly rotate credentials
* Use least-privilege IAM roles for AWS Bedrock
* Use least-privilege Google IAM roles for Google Model Armor, such as roles/modelarmor.user or a higher Model Armor role
