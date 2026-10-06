---
title: "Overview: Creating Rules (cont. 4)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Overview: Creating Rules (cont. 4)."
relates_to: ["bifrost-enterprise-guardrails", "bifrost-enterprise-guardrails-7", "bifrost-enterprise-guardrails-9"]
---

# Overview

> Source: https://docs.getbifrost.ai/enterprise/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Overview: Creating Rules (cont. 4).

## Creating Rules (cont. 4)

  <Tab title="Helm">
    ```yaml theme={null}
    bifrost:
      guardrails:
        rules:
          - id: 1
            name: "Block PII in Prompts"
            description: "Prevent PII from being sent to LLM providers"
            enabled: true
            target: "llm"
            cel_expression: "true"
            apply_to: "input"
            sampling_rate: 100
            timeout: 5000
            provider_config_ids: [1, 2]
          - id: 2
            name: "Content Filter for Responses"
            description: "Filter harmful content from LLM responses"
            enabled: true
            target: "llm"
            cel_expression: "true"
            apply_to: "output"
            sampling_rate: 100
            timeout: 3000
            send_all_conversation_turns: false
            max_turns_to_send: 8
            evaluation_mode: per_turn
            stream_replay_event_interval_ms: 25
            provider_config_ids: [2]
          - id: 3
            name: "Protect GitHub issue creation"
            description: "Inspect arguments before the GitHub tool creates an issue"
            enabled: true
            target: "mcp"
            cel_expression: "mcp_client == 'github' && mcp_tool == 'create_issue'"
            apply_to: "input"
            sampling_rate: 100
            timeout: 2000
            provider_config_ids: [1]
    ```
  </Tab>
</Tabs>

## CEL Expression Examples

CEL (Common Expression Language) determines whether a rule applies using request identity and target-specific metadata. The linked guardrail profiles inspect the actual prompt, response, tool arguments, or tool result; message content is not exposed as a `request.messages` CEL object.

**Always Apply Rule:**

```cel theme={null}
true
```

**Apply Based on LLM Model:**

```cel theme={null}
model.startsWith("gpt-4")
```

**Apply to OpenAI Traffic in Production:**

```cel theme={null}
provider == "openai" && ("x-environment" in headers) && headers["x-environment"] == "production"
```

**Apply to a Team:**

```cel theme={null}
team == "team-platform"
```

**Apply to an MCP Tool:**

```cel theme={null}
mcp_client == "github" && mcp_tool == "create_issue"
```

**Apply Based on an MCP Argument:**

```cel theme={null}
("amount" in mcp_arguments) && mcp_arguments["amount"] > 1000
```

## Linking Rules to Profiles

Rules can be linked to multiple profiles for comprehensive validation:

<Frame>
  <img src="https://mintcdn.com/bifrost/cukTMCqLBY9L8bCo/media/guardrails/query-creation.png?fit=max&auto=format&n=cukTMCqLBY9L8bCo&q=85&s=85f0b1e9ab067bb3e1269340f6010311" alt="Rule configuration showing linked profiles" width="3920" height="3142" data-path="media/guardrails/query-creation.png" />
</Frame>

**Best Practices:**

* Link credential-leakage rules to [Secrets Detection](/enterprise/guardrails/secrets-detection)
* Link PII detection rules to profiles with PII capabilities (Custom Regex PII template, Presidio, Azure AI Language PII, Bedrock, Patronus)
* Link content filtering rules to profiles with content safety features (Azure, Bedrock, Gray Swan)
* Use [Prompt Guardrails](/enterprise/guardrails/prompt-guardrails) for natural-language policies evaluated by a configured Bifrost judge model
* Use Gray Swan when you want its external Cygnal policy service, violation scoring, and threat-detection capabilities
* Use multiple profiles for defense-in-depth (e.g., Bedrock + Patronus for PII, Azure + Gray Swan for content)
* Set appropriate timeouts when using multiple profiles

***

## Managing Profiles

Profiles are reusable configurations for guardrail providers. External providers include credentials, endpoints, and detection thresholds. Custom Regex and Secrets Detection run locally. Prompt Guardrails uses a configured Bifrost LLM provider and model as its judge.

<Frame>
  <img src="https://mintcdn.com/bifrost/ybRKIoKPYjpUizJp/media/guardrails/provider-aws-create.png?fit=max&auto=format&n=ybRKIoKPYjpUizJp&q=85&s=d0f044360dead9bd23408f1a18b1bda0" alt="Guardrail profiles list showing configured providers" width="3500" height="2122" data-path="media/guardrails/provider-aws-create.png" />
</Frame>
