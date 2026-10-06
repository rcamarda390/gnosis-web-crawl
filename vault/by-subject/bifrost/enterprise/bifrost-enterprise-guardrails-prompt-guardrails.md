---
title: "Prompt Guardrails"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails/prompt-guardrails.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Prompt Guardrails."
relates_to: ["bifrost-enterprise-guardrails-prompt-guardrails-2"]
---

# Prompt Guardrails

> Source: https://docs.getbifrost.ai/enterprise/guardrails/prompt-guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Prompt Guardrails.

> Use a configured LLM judge to enforce natural-language policies on LLM and MCP inputs and outputs.

## Overview

<Info>Prompt Guardrails is available in **Bifrost v2.0.0 and above**.</Info>

**Prompt Guardrails** is a Bifrost Enterprise guardrail provider that uses a configured LLM as a judge. The judge evaluates text against a natural-language policy and returns one of two decisions:

* `ALLOW` lets the request or response continue.
* `BLOCK` returns a guardrail intervention with the judge's reason.

Use Prompt Guardrails for semantic policies that are difficult to express as fixed patterns, such as organization-specific conduct rules, domain restrictions, or contextual content policies.

<Note>
  Prompt Guardrails is a blocking guardrail. It does not redact or transform content. For deterministic credential and pattern checks, use [Secrets Detection](/enterprise/guardrails/secrets-detection) or [Custom Regex](/enterprise/guardrails/custom-regex).
</Note>

## How It Works

At runtime:

1. A guardrail rule matches an LLM request or MCP tool execution.
2. Bifrost extracts text from the rule's selected `input`, `output`, or `both` phase.
3. Prompt Guardrails sends that text and the configured natural-language policy to the selected judge model.
4. The judge returns a JSON `ALLOW` or `BLOCK` decision with a short reason.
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
| Leaked API keys, tokens, or credentials | [Secrets Detection](/enterprise/guardrails/secrets-detection) |
| Known text formats or organization-specific identifiers | [Custom Regex](/enterprise/guardrails/custom-regex) |
| Contextual or semantic policy | Prompt Guardrails |

You can attach multiple profiles to one rule for layered protection.

## Judge Model Requirements

The selected judge provider must already be configured and enabled in Bifrost. The judge model must support **Chat Completions** or the **Responses API**. Bifrost prefers Chat Completions and switches to the Responses API when the provider requires it.

The judge request sends only the system prompt, the evaluated content, and the output-token limit. It does not send `response_format` or sampling parameters such as `temperature`, so models without structured-output support, including self-hosted models, can be used as judges. The system prompt instructs the judge to return the JSON decision, and Bifrost validates the reply strictly.

Model-catalog metadata is not required. When the catalog describes the selected model, the UI shows its advertised capabilities as hints, but **Verify** is the authoritative check because it calls the model.

<Note>
  Reasoning models spend output tokens on reasoning before they write the decision. If verification reports that the judge returned no text decision, increase `max_output_tokens`.
</Note>
