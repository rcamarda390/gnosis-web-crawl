---
title: "Plugins: Plugins (continued 2)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/plugins.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Plugins: Plugins (continued 2)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-plugins.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-plugins-3.md
---

# Plugins

> Source: https://docs.getbifrost.ai/deployment-guides/helm/plugins.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Plugins: Plugins (continued 2).

## Plugins (continued 2)

> [tab] Logging
>
> ### Request/Response Logging
>
> > [!NOTE]
> >
> > Logging is auto-loaded when bifrost.client.enableLogging: true and a log store is configured. You do not need to set bifrost.plugins.logging.enabled.
>
> Configure logging via the client block:
>
> | Parameter | Description | Default |
> | - | - | - |
> | bifrost.client.enableLogging | Enable request/response logging | true |
> | bifrost.client.disableContentLogging | Strip message body from logs (HIPAA/PCI) | false |
> | bifrost.client.loggingHeaders | HTTP headers to capture in log metadata | [] |
>
> ```yaml theme={null}
> bifrost:
>   client:
>     enableLogging: true
>     disableContentLogging: false   # set true for HIPAA/compliance
>     loggingHeaders:
>       - "x-request-id"
>       - "x-user-id"
>       - "x-team-id"
> ```
>
> ```bash theme={null}
> # Verify logs are being written
> kubectl port-forward svc/bifrost 8080:8080 &
> curl -s "http://localhost:8080/api/logs?limit=5" | jq .
> ```
>
> See [Client Configuration](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-client.md) for the full reference.

## Plugins (continued 3)

> [tab] Governance
>
> ### Governance
>
> > [!NOTE]
> >
> > Governance is always active for OSS deployments. You do not need to set bifrost.plugins.governance.enabled.
>
> Virtual key enforcement is controlled by the client block:
>
> | Parameter | Description | Default |
> | - | - | - |
> | bifrost.client.enforceAuthOnInference | Require a virtual key (x-bf-vk) on every inference request | false |
> | bifrost.client.dualCredentialConflictBehavior | Enterprise. Handling of requests that carry both an identity-provider token and a virtual key: prefer_idp, prefer_vk, or error. See [Requests with both an identity token and a virtual key](by-subject/bifrost/enterprise/bifrost-enterprise-user-provisioning.md) | prefer_idp |
>
> ```yaml theme={null}
> bifrost:
>   client:
>     enforceAuthOnInference: true   # require virtual key on all inference requests
> ```
>
> Define virtual keys, budgets, rate limits, and routing rules in bifrost.governance.*. See the [Governance](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-governance.md) page.
