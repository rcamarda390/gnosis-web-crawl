---
title: "Client Configuration: Agent Gateway destination permissions"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/client.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Client Configuration: Agent Gateway destination permissions."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-client.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-client-3.md
---

# Client Configuration

> Source: https://docs.getbifrost.ai/deployment-guides/helm/client.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Client Configuration: Agent Gateway destination permissions.

## Agent Gateway destination permissions

| Helm value | Rendered config.json field | Default |
| - | - | - |
| bifrost.client.a2aPrivateAllowlist | client.a2a_private_allowlist | [] |
| bifrost.agents[].credential_origins | agents[].credential_origins | [] |

The global allowlist permits private or loopback hosts, IP addresses, and CIDR ranges for card discovery, OAuth, and runtime HTTP or gRPC connections. Entries must not contain a scheme, port, or path. Link-local and cloud metadata destinations remain blocked.

The per-agent list permits runtime origins outside the card's own origin, which is automatically permitted. Use an HTTP(S) scheme, hostname, and optional port without a path, userinfo, query, or fragment. Up to 32 unique additional origins are accepted. This check applies even without configured runtime authentication.

For a public card that advertises a private runtime at https://research.internal:9000, configure both:

```yaml theme={null}
bifrost:
  client:
    a2aPrivateAllowlist:
      - research.internal
  agents:
    - name: library-research
      agent_card_url: https://cards.example.com/.well-known/agent-card.json
      credential_origins:
        - https://research.internal:9000
```

Adding an origin does not grant private-network access, and adding a host to the network allowlist does not approve a different runtime origin. If the card or OAuth server is also private, include its destination in a2aPrivateAllowlist too. See [Agent Gateway authentication](https://docs.getbifrost.ai/features/agent-gateway/authentication.md#additional-agent-endpoints) for credentials and TLS examples.

Agent entries use the config.json field names unchanged, including credential_origins; the client value uses the chart's camelCase name. Registrations are reconciled at startup. See [source-of-truth behavior](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-source-of-truth.md) before managing the same agent through Helm and the dashboard.
