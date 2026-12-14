---
title: "Troubleshooting: Agent registration fails with \"runtime origin is not permitted\""
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/troubleshooting.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Troubleshooting: Agent registration fails with \"runtime origin is not permitted\"."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-troubleshooting.md
  - by-subject/bifrost/features/bifrost-features-agent-gateway-troubleshooting-3.md
---

# Troubleshooting

> Source: https://docs.getbifrost.ai/features/agent-gateway/troubleshooting.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Troubleshooting: Agent registration fails with "runtime origin is not permitted".

## Agent registration fails with "runtime origin is not permitted"

A successful Fetch only loads the card for inspection. It does not authorize the runtime addresses advertised in that card.

For example, a card at http://127.0.0.1:19181/.well-known/agent-card.json can advertise a JSON-RPC runtime at http://127.0.0.1:19182/rpc. These are different origins because their ports differ. Even if the runtime is reachable and accepts requests, Bifrost requires approval to use that origin.

If none of the card's supported runtime interfaces has an approved origin, creating or updating an enabled agent fails. The dashboard shows Unable to save agent, and the management API returns HTTP 400:

```json theme={null}
{
  "is_bifrost_error": true,
  "status_code": 400,
  "error": {
    "message": "invalid agent registration: create upstream SDK client: upstream runtime origin is not permitted by credential_origins"
  },
  "extra_fields": {
    "routing_info": {}
  }
}
```

A failed create does not save the registration, so a consumer cannot connect to it yet. A failed update leaves the existing registration unchanged. Bifrost rejects the unapproved origin before sending a runtime request.

1. Expand [Additional agent endpoints](by-subject/bifrost/features/bifrost-features-agent-gateway-authentication.md) in the agent form. The badge shows how many advertised origins need approval.
2. Click Allow beside the runtime origin you trust, then create or save the agent. In this example, approve http://127.0.0.1:19182, without /rpc.
3. Connect your A2A client to the registered agent's gateway card URL and retry the request.

For file-based configuration, add the origin to agents[].credential_origins in config.json or bifrost.agents[].credential_origins in Helm values. Origin approval applies even when the runtime requires no authentication.

## Agent registration fails with "runtime origin is not permitted" (cont. 1)

Private runtime destinations also need their host, IP, or CIDR in [Agent Settings → Private Network Allowlist](by-subject/bifrost/features/bifrost-features-agent-gateway-configuration.md), client.a2a_private_allowlist in config.json, or bifrost.client.a2aPrivateAllowlist in Helm values. Allowing 127.0.0.1 there permits private-network access but does not approve every port as an agent runtime origin.

## A caller is denied

Check that the agent is enabled and the caller's credential is valid. For restricted agents, grant the virtual key access to that registration.

In Enterprise, check the user's access profile and any project named on the request. Project membership alone does not guarantee an agent grant, and Allow any virtual key does not override project restrictions. A request that names a user is governed as that user even when it carries no virtual key, for example one from Bifrost Edge, a dashboard session, or an auth proxy. Grant the agent through one of the user's access profiles, or enable Allow any virtual key on the agent.

If the agent is reached but its LLM or MCP call is denied, grant those resources separately. An agent grant does not grant model or tool access.

See [access control](by-subject/bifrost/features/bifrost-features-agent-gateway-access-control.md) for the configuration and scope rules.

## The card selects the wrong authentication

Use Configure manually under request authentication. Supply the credential your server actually accepts, or choose no runtime authentication if the server intentionally accepts the forwarded Bifrost identity instead.

If forwarding and runtime authentication use the same header, choose which value should win. See [header collisions](by-subject/bifrost/features/bifrost-features-agent-gateway-authentication.md).

## The task failed but the request succeeded

An A2A task's state and a gateway operation's status describe different outcomes. Open the conversation, read the failed or rejected task's status message, then inspect its correlated LLM and MCP logs. Task-state filters apply where the row records a state; a SendMessage operation can expose the state only in its returned task payload.
