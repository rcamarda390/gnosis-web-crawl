---
title: "Authentication: Additional agent endpoints"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/authentication.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Authentication: Additional agent endpoints."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-authentication.md
  - by-subject/bifrost/features/bifrost-features-agent-gateway-authentication-3.md
---

# Authentication

> Source: https://docs.getbifrost.ai/features/agent-gateway/authentication.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Authentication: Additional agent endpoints.

## Additional agent endpoints

The card's origin is automatically permitted for runtime requests. If the card advertises a runtime endpoint on another origin, add that origin under Additional agent endpoints in the agent's create or edit form. Every runtime endpoint must pass this check, even when no request authentication is configured, because callers can supply their own upstream credential headers.

An origin includes the scheme, hostname, and port. For example, https://research.internal:9000 permits that service. It does not permit http://research.internal:9000 or https://research.internal:9443. Do not include a path, query, fragment, username, or password.

```mermaid theme={null}
%%{init: {"flowchart": {"rankSpacing": 20, "nodeSpacing": 30}, "themeVariables": {"fontSize": "14px"}}}%%
flowchart TD
    Destination["Runtime endpoint"] --> Network{"Network permitted?"}
    Network -->|No| Block["Block request"]
    Network -->|Yes| Origin{"Origin permitted?"}
    Origin -->|No| Block
    Origin -->|Yes| Send["Send request"]
```

The origin check protects configured runtime authentication, caller-provided upstream headers, the caller's accepted Bifrost credential when forwarding is enabled, and runtime TLS client certificates. A private destination also needs permission in the global [Private Network Allowlist](by-subject/bifrost/features/bifrost-features-agent-gateway-configuration.md). Adding a credential origin does not grant private-network access.

For a bare gRPC target such as research.internal:9000, use https://research.internal:9000 as the credential origin because the bare target uses TLS. Default ports match their implicit forms, so https://research.example.com:443 and https://research.example.com identify the same origin.

For a card at https://cards.example.com/.well-known/agent-card.json that advertises https://research.internal:9000, configure both:

## Additional agent endpoints (cont. 1)

| Setting | Value |
| - | - |
| Agent Settings → Private Network Allowlist | research.internal |
| Agent registration → Additional agent endpoints | https://research.internal:9000 |

> [tab] Web UI
>
> After fetching the card, expand Additional agent endpoints under Request authentication. A red approval badge identifies advertised addresses outside the card's origin. Select Allow for each address you trust. Pending suggestions stay above added endpoints.
>
> Approved card addresses appear as read-only labels with a remove button. Select Add endpoint to enter another origin manually; these entries remain editable. Save the registration to apply the changes. Suggestions are not granted automatically.
>
> The section links to Agent Settings because private addresses also need permission in the global Private Network Allowlist. Supplying additional origins requires dashboard authentication.
>
> The example below uses a local card with separate HTTP and gRPC interfaces to show a pending suggestion, an approved address, and a manually entered endpoint. Replace these addresses with your agent's origins.
>
> Additional agent endpoints with an advertised address awaiting approval, an approved read-only address, and an editable manual entry
