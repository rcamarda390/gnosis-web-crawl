---
title: "Authentication: Forward the caller's Bifrost authentication"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/authentication.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Authentication: Forward the caller's Bifrost authentication."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-authentication.md
  - by-subject/bifrost/features/bifrost-features-agent-gateway-authentication-3.md
  - by-subject/bifrost/features/bifrost-features-agent-gateway-authentication-5.md
---

# Authentication

> Source: https://docs.getbifrost.ai/features/agent-gateway/authentication.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Authentication: Forward the caller's Bifrost authentication.

## Forward the caller's Bifrost authentication

Bifrost strips the caller's Bifrost authentication credential before forwarding a request to an agent by default. This keeps the gateway credential from being sent to an external server unless you explicitly configure that registration to receive it.

If your agent uses Bifrost's LLM or MCP gateway, enable Forward Bifrost authentication so it can reuse the caller's Bifrost credential on those calls. Configure the agent server to send that credential to Bifrost, preserving the original caller's access rules and usage attribution.

This toggle controls the accepted Bifrost credential. Other application headers follow the normal forwarding rules; they do not require this toggle.

Bifrost forwards the credential it accepted for the incoming request, using that credential's header. For a caller using x-bf-vk, the agent receives x-bf-vk. This is opt-in and disabled by default.

With forwarding enabled, the caller's credential follows this path:

```mermaid theme={null}
sequenceDiagram
    participant Client as Your application
    participant Gateway as Agent Gateway
    participant Agent as Your agent
    participant Models as Bifrost LLM / MCP gateway
    Client->>Gateway: Agent request with x-bf-vk: caller-key
    Note over Gateway: Validate the caller's credential
    Gateway->>Agent: Forward x-bf-vk when forwarding is enabled
    Agent->>Models: Model or tool request with x-bf-vk: caller-key
    Note over Models: Apply caller access rules and attribute usage
```

> [!NOTE]
>
> The gateway toggle covers Bifrost → agent. Your server must handle agent → Bifrost. Keep the forwarded credential scoped to the request, including asynchronous task work, and send it only to your Bifrost endpoint.

## If both use the same header

Configured request authentication and forwarded Bifrost authentication can coexist when their headers differ. For example, X-Agent-Key authenticates the agent server while x-bf-vk identifies the caller for later Bifrost calls.

When both need the same header, select a policy:

| Option | Result |
| - | - |
| Keep the configured agent authentication | The configured credential wins on a collision. The accepted Bifrost credential is forwarded when its header has no configured value. This is the default. |
| Use the incoming Bifrost authentication | The accepted Bifrost credential replaces the configured credential on the same header. |

The same-header policy menu with options to keep configured agent authentication or use incoming Bifrost authentication

> [!TIP]
>
> For an agent that relies entirely on the forwarded credential, enable Configure manually, select No authentication, then enable Forward Bifrost authentication. Leave card authentication configured if fetching the card still requires a separate secret.

Once your agent reuses the caller's credential, [attach the correlation headers](by-subject/bifrost/features/bifrost-features-agent-gateway-integrating-your-agent.md) to its model and tool calls too. These headers let you follow the calls from the agent's task in Agent Logs.
