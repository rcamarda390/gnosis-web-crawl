---
title: "Agent access"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/access-control.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Agent access."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-access-control-2.md
---

# Agent access

> Source: https://docs.getbifrost.ai/features/agent-gateway/access-control.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Agent access.

> Grant agents to virtual keys, use enterprise access profiles, and scope requests to projects.

Registering an agent gives it a gateway address. Grants decide which authenticated callers can use it.

Start with a dedicated virtual key for your application. Add more callers as you need them. Agent access is separate from permission to use LLM providers or MCP tools, so an agent grant alone does not authorize the agent's later LLM or MCP calls.

> [!WARNING]
>
> For a protected gateway, enable authentication enforcement. Without it, requests that present no identity can pass through anonymously; explicit grants do not make anonymous traffic private. Set client.enforce_auth_on_inference to true, or bifrost.client.enforceAuthOnInference: true in Helm.

Any request that names a known Bifrost user is governed as that user, however the user was authenticated. In Enterprise that includes an identity-provider token, a dashboard session, a Bifrost Edge or Bifrost CLI session, an identity-aware [auth proxy](by-subject/bifrost/enterprise/bifrost-enterprise-auth-proxy-generic-proxy.md), and a management API key, which names the user who created it. The agent must be enabled, and the user needs a grant from an access profile or an agent with Allow any virtual key enabled; otherwise the request is refused.

## Grant a virtual key access

In Agent Gateway, add or edit an agent, find Access, and choose Add key. Select the virtual keys that should call this agent and save.

An agent's explicit virtual-key grant and Allow any virtual key toggle

You can also edit a virtual key's Agent access and add the agent by its registration name. Both views manage the same grant.

The virtual-key edit sheet's Agent access section with registered agent grants

Send that key on your client requests:

```http theme={null}
x-bf-vk: <your-virtual-key>
```

The key must be valid and active. A key granted library-research can call that agent's gateway routes; it does not gain access to every other registered agent.

## Allow any virtual key

Enable Allow any virtual key when every valid virtual key should be able to reach the agent without an explicit grant. In Enterprise, authenticated users also receive this default agent access. An admitted project's access rule still applies.

Allow any virtual key enabled in the agent registration form

The toggle preserves explicit selections. If you select two keys, enable it, then disable it later, those two grants remain. While the toggle is on, those selections are hidden because other valid callers have default access too.

> [!NOTE]
>
> This setting does not create credentials, activate disabled keys, or authenticate a caller. It also does not replace project membership or a project's access restrictions.
