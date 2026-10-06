---
title: "Check Point's AI Agent Security: How It Works"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/checkpoint.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Check Point's AI Agent Security: How It Works."
relates_to: ["bifrost-integrations-guardrails-checkpoint", "bifrost-integrations-guardrails-checkpoint-3"]
---

# Check Point's AI Agent Security

> Source: https://docs.getbifrost.ai/integrations/guardrails/checkpoint.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Check Point's AI Agent Security: How It Works.

## How It Works

1. Create a provider configuration for Check Point's AI Agent Security in Bifrost.
2. Attach the configuration to a guardrail rule.
3. Set the rule to run on `input`, `output`, or `both`.
4. When the rule matches, Bifrost converts the retained conversation into Check Point's OpenAI-style `messages` format.
5. Bifrost sends the messages, Check Point project ID, breakdown request, and Bifrost request metadata to `POST /v2/guard`.
6. Check Point evaluates the latest interaction using the earlier messages as context and returns a `flagged` decision.
7. Bifrost applies the provider's configured `action`.
8. Bifrost records detector summaries and Check Point's request UUID in guardrail diagnostics when available.

When `action` is `redact`, Bifrost also sends `payload: true` so Check Point can return supported finding locations:

```json theme={null}
{
  "messages": [
    {
      "role": "system",
      "content": "You are a support assistant."
    },
    {
      "role": "user",
      "content": "Email me at alex@example.com"
    }
  ],
  "project_id": "project-1234567890",
  "payload": true,
  "breakdown": true,
  "metadata": {
    "bifrost_source": "input",
    "bifrost_provider": "openai",
    "bifrost_model": "gpt-5.4"
  }
}
```

Both runtime screening and **Verify** use `POST /v2/guard`. Verification checks that Bifrost can make a normal screening request with the configured credentials and project, so it can appear in Check Point request logs. There is no separate no-event health-check call.

## Configuration Fields

| Field | Type | Required | Default | Description |
| - | - | - | - | - |
| `api_key` | string | Yes | - | Check Point API key. Supports `env.LAKERA_GUARD_API_KEY`. |
| `project_id` | string | Yes | - | Check Point project ID. The policy assigned to this project controls screening behavior. |
| `base_url` | string | No | `https://api.lakera.ai` | Check Point API base. Use a regional or enterprise base when required. Bifrost accepts the API root, `/v2`, or the full `/v2/guard` endpoint and normalizes it. |
| `action` | enum | No | `block` | `block`, `detect_only`, or `redact`. |
| `redaction_strategy` | enum | No | `replace` | Replacement strategy for non-reversible runtime redaction: `replace`, `mask`, or `hash`. |
| `redaction_mode` | enum | No | `runtime` | `runtime`, `logs_only`, or `runtime_reversible`. See [Redaction Modes](/enterprise/guardrails/redaction). |
| `timeout` | integer | No | `30` | Provider execution timeout in seconds. |
