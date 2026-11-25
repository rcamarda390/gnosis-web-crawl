---
title: "Prompt Guardrails"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails/prompt-guardrails.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Prompt Guardrails."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-prompt-guardrails-2.md
---

# Prompt Guardrails

> Source: https://docs.getbifrost.ai/enterprise/guardrails/prompt-guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Prompt Guardrails.

> Use a configured LLM or decision model as a judge to enforce natural-language policies on LLM and MCP inputs and outputs.

## Overview

> [!NOTE]
>
> Prompt Guardrails is available in Bifrost v2.0.0 and above.

Prompt Guardrails is a Bifrost Enterprise guardrail provider that uses a configured model as a judge: an LLM, or a decision model. The judge evaluates text against a natural-language policy, and the result is one of two decisions:

* ALLOW lets the request or response continue.
* BLOCK returns a guardrail intervention with the judge's reason (an LLM judge) or the profile name (a decision model judge).

Use Prompt Guardrails for semantic policies that are difficult to express as fixed patterns, such as organization-specific conduct rules, domain restrictions, or contextual content policies.

> [!NOTE]
>
> Prompt Guardrails is a blocking guardrail. It does not redact or transform content. For deterministic credential and pattern checks, use [Secrets Detection](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-secrets-detection.md) or [Custom Regex](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-custom-regex.md).

## How It Works

At runtime:

1. A guardrail rule matches an LLM request or MCP tool execution.
2. Bifrost extracts text from the rule's selected input, output, or both phase.
3. Prompt Guardrails sends that text and the configured natural-language policy to the selected judge model.
4. An LLM judge returns a JSON ALLOW or BLOCK decision with a short reason. A decision model judge returns the probability that the text violates the policy, and Bifrost blocks when it reaches the profile's block_threshold.
5. Bifrost continues processing or returns a guardrail intervention.

The evaluated content is sent separately from the judge's system prompt and encoded as JSON. The internal judge request skips the guardrail plugin pipeline so it cannot recursively invoke Prompt Guardrails.

Prompt Guardrails evaluates extracted text. It does not inspect image pixels or binary file contents. A phase containing no text is allowed without making a judge call.

## When to Use Prompt Guardrails

Prompt Guardrails is a good fit when a policy depends on meaning or context:

* Block requests asking the model to impersonate a company employee.
* Prevent responses from making definitive medical diagnoses.
* Restrict discussion of unreleased product information.
* Enforce a customer-specific communication or content policy.

Prefer deterministic providers when the condition has an exact representation:

| Requirement | Recommended provider |
| - | - |
| Leaked API keys, tokens, or credentials | [Secrets Detection](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-secrets-detection.md) |
| Known text formats or organization-specific identifiers | [Custom Regex](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-custom-regex.md) |
| Contextual or semantic policy | Prompt Guardrails |

You can attach multiple profiles to one rule for layered protection.
