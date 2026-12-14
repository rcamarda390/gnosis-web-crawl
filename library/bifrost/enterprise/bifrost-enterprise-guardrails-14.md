---
title: "Overview: Attaching Guardrails to API Calls"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Overview: Attaching Guardrails to API Calls."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-13.md
---

# Overview

> Source: https://docs.getbifrost.ai/enterprise/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Overview: Attaching Guardrails to API Calls.

## Attaching Guardrails to API Calls

Once configured, attach guardrails to your LLM requests using custom headers:

Single Guardrail:

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "x-bf-guardrail-id: bedrock-prod-guardrail" \
  -d '{
    "model": "gpt-4o-mini",
    "messages": [
      {
        "role": "user",
        "content": "Help me with this task"
      }
    ]
  }'
```

Multiple Guardrails (Sequential):

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "x-bf-guardrail-ids: bedrock-prod-guardrail,azure-content-safety-001" \
  -d '{
    "model": "gpt-4o-mini",
    "messages": [
      {
        "role": "user",
        "content": "Help me with this task"
      }
    ]
  }'
```

Guardrail Configuration in Request:

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-4o-mini",
    "messages": [
      {
        "role": "user",
        "content": "Help me with this task"
      }
    ],
    "bifrost_config": {
      "guardrails": {
        "input": ["bedrock-prod-guardrail"],
        "output": ["patronus-ai-001"],
        "async": false
      }
    }
  }'
```

## Guardrail Response Handling

An allowed request returns the model's response, with any masking your rules apply.

When a guardrail blocks, Bifrost returns HTTP 400 with type: "guardrail_intervention". The message carries the guardrail's reason. For an input rule, the request is not sent to the model; for an output rule, the model's response is replaced by the error. A blocked stream ends with the same guardrail_intervention error.

Trimmed example:

```json theme={null}
{
  "type": "guardrail_intervention",
  "is_bifrost_error": false,
  "status_code": 400,
  "error": {
    "type": "guardrail_intervention",
    "message": "Blocked by Noma AI-DR policy: Email detected in the user prompt"
  },
  "extra_fields": {
    "request_type": "chat_completion"
  }
}
```

Use type (or error.type) equal to guardrail_intervention to tell guardrail blocks apart from other 400 errors.

## Provider Failures

A guardrail provider can fail to return a usable verdict: its API errors or is unreachable, the call exceeds the rule's timeout, or the response is invalid or partial, such as when the provider skips some of its checks. By default, Bifrost lets traffic through, logs a warning, and lists the profile under providers_failed on the guardrail span. Other rules and profiles still run, so another rule can still block.

Turn on Block when guardrail is unavailable on a rule (fail_closed: true in config files, failClosed: true through the API) to block instead. The block applies wherever the rule enforces: inputs checked before or in parallel with the LLM call, non-streaming and held streaming outputs, runtime-redaction streams, and MCP tool arguments and results. It does not apply to monitor mode, and a profile that only detects or redacts the logs never blocks, since it could not have changed what was sent. With Block when guardrail is unavailable on, a failed profile that can block or redact also stops the rule, so the profiles after it do not run. A profile that only detects or redacts the logs never stops the rule.

The block returns the same 400 guardrail_intervention error as a policy block, with code set to guardrail_unavailable. The message names the profile, and the provider's own error stays in the logs. When another rule blocks the same request, its policy reason is returned instead.

```json theme={null}
{
  "type": "guardrail_intervention",
  "is_bifrost_error": false,
  "status_code": 400,
  "error": {
    "type": "guardrail_intervention",
    "code": "guardrail_unavailable",
    "message": "Request blocked: guardrail check failed for \"model-armor-prod\""
  }
}
```

Use error.code equal to guardrail_unavailable to tell a provider outage, which may succeed on retry, apart from a policy violation.
