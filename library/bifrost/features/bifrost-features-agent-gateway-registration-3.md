---
title: "Register your first agent: Register from deployment configuration"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/registration.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Register your first agent: Register from deployment configuration."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-registration.md
  - by-subject/bifrost/features/bifrost-features-agent-gateway-registration-2.md
  - by-subject/bifrost/features/bifrost-features-agent-gateway-registration-4.md
---

# Register your first agent

> Source: https://docs.getbifrost.ai/features/agent-gateway/registration.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Register your first agent: Register from deployment configuration.

## Register from deployment configuration

> [tab] config.json
>
> Add an agents entry to your configuration:
>
> ```json theme={null}
> {
>   "agents": [
>     {
>       "name": "library-research",
>       "agent_card_url": "https://research.example.com/.well-known/agent-card.json",
>       "enabled": true,
>       "allow_by_default": false,
>       "virtual_key_ids": ["YOUR_VIRTUAL_KEY_ID"],
>       "forward_accepted_credential": true,
>       "runtime_auth": {
>         "type": "headers",
>         "headers": {"Authorization": "env.RESEARCH_AGENT_AUTHORIZATION"}
>       }
>     }
>   ]
> }
> ```
>
> The virtual key must already exist or be declared in the deployment. Use its ID here, not its secret value. A runtime credential is only needed if your agent requires one.

> [tab] Helm
>
> The chart passes bifrost.agents into the top-level agents configuration. Agent fields use snake\_case, just as in config.json.
>
> ```yaml theme={null}
> bifrost:
>   agents:
>     - name: library-research
>       agent_card_url: https://research.example.com/.well-known/agent-card.json
>       enabled: true
>       allow_by_default: false
>       virtual_key_ids:
>         - YOUR_VIRTUAL_KEY_ID
>       forward_accepted_credential: true
>       runtime_auth:
>         type: headers
>         headers:
>           Authorization: env.RESEARCH_AGENT_AUTHORIZATION
> ```
>
> Supply RESEARCH_AGENT_AUTHORIZATION as the complete header value, such as Bearer <agent-token>, through your deployment's secret mechanism. See [Helm secret management](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-secret-management.md).

Declarations reconcile by registration name at startup. Under the default split source of truth, removing an entry from the file does not delete its stored registration. With source_of_truth: "config.json", a present agents list is authoritative. See [source of truth](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-source-of-truth.md) before mixing file and dashboard changes.

## Register from deployment configuration (cont. 1)

> [accordion] Manage registrations through the API
>
> The [API reference](https://docs.getbifrost.ai/api-reference/agent-gateway/register-agent.md) documents registration and card inspection endpoints. Management requests use dashboard or API authentication; that is separate from the credential used to call an agent.
>
> PUT /api/agents/{name} replaces the registration. Include the settings and collections you intend to keep. Omitting authentication or virtual-key IDs can remove them. The registration name stays fixed; use a new registration if you need a different route name.

## Make your first request

Use a virtual key granted access to this registration:

```bash theme={null}
curl http://localhost:8080/agents/a2a/library-research/.well-known/agent-card.json \
  -H "x-bf-vk: $BIFROST_VK"
```

Then send a message over JSON-RPC. This example uses A2A v1 method names and JSON field names.

```bash theme={null}
curl http://localhost:8080/agents/a2a/library-research/json-rpc \
  -H "x-bf-vk: $BIFROST_VK" \
  -H "Content-Type: application/json" \
  -H "A2A-Version: 1.0" \
  -d '{
    "jsonrpc": "2.0",
    "id": "research-1",
    "method": "SendMessage",
    "params": {
      "message": {
        "messageId": "question-1",
        "role": "user",
        "parts": [{"text": "Explain how to reuse one HTTP client across requests."}]
      }
    }
  }'
```

The agent may return a message or a task. See [Messages, tasks, and events](by-subject/bifrost/features/bifrost-features-agent-gateway-messages-and-tasks.md) to continue the conversation or follow a task's progress.
