---
title: "Overview: Creating Rules (cont. 4)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Overview: Creating Rules (cont. 4)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-7.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-9.md
---

# Overview

> Source: https://docs.getbifrost.ai/enterprise/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Overview: Creating Rules (cont. 4).

## Creating Rules (cont. 4)

> [tab] Helm
>
> ```yaml theme={null}
> bifrost:
>   guardrails:
>     rules:
>       - id: 1
>         name: "Block PII in Prompts"
>         description: "Prevent PII from being sent to LLM providers"
>         enabled: true
>         target: "llm"
>         cel_expression: "true"
>         apply_to: "input"
>         sampling_rate: 100
>         timeout: 5000
>         provider_config_ids: [1, 2]
>       - id: 2
>         name: "Content Filter for Responses"
>         description: "Filter harmful content from LLM responses"
>         enabled: true
>         target: "llm"
>         cel_expression: "true"
>         apply_to: "output"
>         sampling_rate: 100
>         timeout: 3000
>         send_all_conversation_turns: false
>         max_turns_to_send: 8
>         evaluation_mode: per_turn
>         stream_replay_event_interval_ms: 25
>         provider_config_ids: [2]
>       - id: 3
>         name: "Protect GitHub issue creation"
>         description: "Inspect arguments before the GitHub tool creates an issue"
>         enabled: true
>         target: "mcp"
>         cel_expression: "mcp_client == 'github' && mcp_tool == 'create_issue'"
>         apply_to: "input"
>         sampling_rate: 100
>         timeout: 2000
>         provider_config_ids: [1]
> ```

## CEL Expression Examples

CEL (Common Expression Language) determines whether a rule applies using request identity and target-specific metadata. The linked guardrail profiles inspect the actual prompt, response, tool arguments, or tool result; message content is not exposed as a request.messages CEL object.

Always Apply Rule:

```cel theme={null}
true
```

Apply Based on LLM Model:

```cel theme={null}
model.startsWith("gpt-4")
```

Apply to OpenAI Traffic in Production:

```cel theme={null}
provider == "openai" && ("x-environment" in headers) && headers["x-environment"] == "production"
```

Apply to a Team:

```cel theme={null}
team == "<team-id>"
```

Apply to Virtual Keys:

```cel theme={null}
virtual_key in ["<virtual-key-id>", "<another-virtual-key-id>"]
```

Skip Fast-Tier OpenAI Traffic:

```cel theme={null}
!(provider == "openai" && service_tier in ["fast", "priority", "ultrafast"])
```

Apply to an MCP Tool:

```cel theme={null}
mcp_client == "github" && mcp_tool == "create_issue"
```

Apply Based on an MCP Argument:

```cel theme={null}
("amount" in mcp_arguments) && mcp_arguments["amount"] > 1000
```

## Linking Rules to Profiles

Rules can be linked to multiple profiles for comprehensive validation:

Rule configuration showing multiple linked profiles and their execution order

Best Practices:

* Link credential-leakage rules to [Secrets Detection](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-secrets-detection.md)
* Link PII detection rules to profiles with PII capabilities (Custom Regex PII template, Presidio, Azure AI Language PII, Bedrock, Patronus)
* Link content filtering rules to profiles with content safety features (Azure, Bedrock, Gray Swan)
* Use [Prompt Guardrails](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-prompt-guardrails.md) for natural-language policies evaluated by a configured Bifrost judge model
* Use Gray Swan when you want its external Cygnal policy service, violation scoring, and threat-detection capabilities
* Use multiple profiles for defense-in-depth (e.g., Bedrock + Patronus for PII, Azure + Gray Swan for content)
* Set appropriate timeouts when using multiple profiles
