---
title: "Push notifications: Check delivery and errors (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/push-notifications.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Push notifications: Check delivery and errors (cont. 1)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-push-notifications.md
  - by-subject/bifrost/features/bifrost-features-agent-gateway-push-notifications-2.md
---

# Push notifications

> Source: https://docs.getbifrost.ai/features/agent-gateway/push-notifications.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Push notifications: Check delivery and errors (cont. 1).

## Check delivery and errors (cont. 1)

> [accordion] Use a private callback during development
>
> Bifrost blocks delivery to private and loopback callback destinations by default. For a controlled development or test environment, enable this server setting in config.json:
>
> ```json theme={null}
> {
>   "server": {
>     "read_buffer_size": 65536,
>     "a2a_allow_private_push_callbacks": true
>   }
> }
> ```
>
> read_buffer_size is required by the server configuration schema and controls the HTTP header read buffer. It is unrelated to private callback delivery; keep your existing value when updating this configuration.
>
> The equivalent Helm value is:
>
> ```yaml theme={null}
> bifrost:
>   server:
>     a2aAllowPrivatePushCallbacks: true
> ```
>
> This option is configured at server startup and is not available in the dashboard.
>
> > [!WARNING]
> >
> > Keep a2a_allow_private_push_callbacks disabled in production. Enable it only in controlled development or test environments. It allows callback delivery to private and loopback addresses that Bifrost normally blocks.

Next, [Export agent telemetry](by-subject/bifrost/features/bifrost-features-agent-gateway-connectors.md) to send agent traces and metrics to your observability tools.
