---
title: "CrowdStrike AIDR: How It Works"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/crowdstrike-aidr.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use CrowdStrike AIDR: How It Works."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-crowdstrike-aidr.md
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-crowdstrike-aidr-3.md
---

# CrowdStrike AIDR

> Source: https://docs.getbifrost.ai/integrations/guardrails/crowdstrike-aidr.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CrowdStrike AIDR: How It Works.

## How It Works

1. Create a Bifrost guardrail provider with provider_name: "crowdstrike-aidr".
2. Attach that provider configuration to one or more guardrail rules.
3. When a rule matches, Bifrost extracts text content and tool context from the request or response.
4. Bifrost calls AIDR at {base_url}/v1/guard_chat_completions with event_type: "input" or event_type: "output".
5. AIDR evaluates the payload with the policy assigned to your collector.
6. If AIDR returns blocked: true, Bifrost returns GUARDRAIL_INTERVENED and does not continue that request/response path.
7. If AIDR returns transformed: true with guard_output, Bifrost applies the transformed text to the request or response.
8. If AIDR returns neither blocked nor transformed, Bifrost allows the original content through.

## Payload Sent To AIDR

Bifrost sends AIDR an OpenAI Chat Completions-shaped guard_input payload:

```json theme={null}
{
  "event_type": "input",
  "guard_input": {
    "messages": [
      {
        "role": "system",
        "content": "You are a helpful assistant."
      },
      {
        "role": "user",
        "content": "Find the employee record for Jane Doe."
      }
    ],
    "tools": [
      {
        "type": "function",
        "function": {
          "name": "hr_lookup",
          "description": "Return employee details by name"
        }
      }
    ]
  },
  "app_id": "bifrost-production",
  "collector_instance_id": "prod-us-east-1",
  "llm_provider": "openai",
  "model": "gpt-4o-mini"
}
```

Bifrost sets:

| Field | Source |
| - | - |
| event_type | Guardrail rule phase: input or output |
| guard_input.messages | Text fields extracted by the guardrail layer from chat, Responses API, text completions, rerank queries/documents, image prompts, and other text-bearing request/response objects |
| guard_input.tools | Chat tool definitions from the request, when present |
| tool_calls and tool_call_id | Assistant tool calls and tool response IDs, when present |
| app_id | Optional value from the CrowdStrike provider configuration |
| collector_instance_id | Optional value from the CrowdStrike provider configuration |
| llm_provider | Provider selected by Bifrost for the LLM request |
| model | Model requested through Bifrost |

## Configuration Fields

| Field | Type | Required | Default | Description |
| - | - | - | - | - |
| api_key | string | Yes | - | AIDR collector token. Use env.CS_AIDR_TOKEN for production. |
| base_url | string | No | https://api.crowdstrike.com/aidr/aiguard | AIDR API base URL. Bifrost appends /v1/guard_chat_completions; it also accepts a value that already includes that suffix. |
| app_id | string | No | - | Application or service identifier shown in AIDR logs. |
| collector_instance_id | string | No | - | Deployment or instance label shown in AIDR logs. |
| timeout | integer | No | 30 | Provider execution timeout in seconds. In config.json, this is a provider-level field. In the management API and UI, it is submitted with the provider config and stored as the provider timeout. |

> [!TIP]
>
> Use the base URL and collector token from the CrowdStrike AIDR collector's configuration page. Regional tenants commonly use base URLs under https://api.us-2.crowdstrike.com/aidr/aiguard or https://api.eu-1.crowdstrike.com/aidr/aiguard.

## Configuration

> [tab] Web UI
>
> 1. Go to Guardrails > Providers.
> 2. Select CrowdStrike AIDR.
> 3. Click Add Configuration.
>
> CrowdStrike AIDR configuration in Bifrost dashboard
>
> 4. Enter a descriptive Name, such as crowdstrike-aidr-prod.
> 5. Set Collector Token directly or through an environment variable such as env.CS_AIDR_TOKEN.
> 6. Set Base URL to the AIDR base URL from the collector configuration. Leave it empty to use https://api.crowdstrike.com/aidr/aiguard.
> 7. Optionally set App ID and Collector Instance ID to improve AIDR log attribution.
> 8. Set the timeout and save the configuration.
> 9. Go to Guardrails > Configuration and attach the CrowdStrike AIDR profile to an input, output, or both-phase rule.
