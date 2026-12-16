---
title: "Security hardening: 4. Tighten both header allowlists"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/moving-from-oss/security-hardening.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Security hardening: 4. Tighten both header allowlists."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-moving-from-oss-security-hardening.md
---

# Security hardening

> Source: https://docs.getbifrost.ai/enterprise/moving-from-oss/security-hardening.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security hardening: 4. Tighten both header allowlists.

## 4. Tighten both header allowlists

Bifrost has two distinct header controls and both should be locked down in production. They live at different points in the request path:

| Control | Schema field | What it gates |
| - | - | - |
| CORS / WebSocket allowlist | client.allowed_headers | Headers callers can send TO Bifrost over CORS / WebSocket |
| Provider-forwarded allowlist | client.header_filter_config.allowlist | Which x-bf-eh-* prefixed headers Bifrost forwards FROM clients TO upstream LLM providers |

## CORS / WebSocket allowlist

Narrow allowed_headers to the minimum your callers actually need - typically Authorization, Content-Type, a tracing header, and any Bifrost-specific headers documented in [Request Options](by-subject/bifrost/providers/bifrost-providers-request-options.md):

```json theme={null}
{
  "client": {
    "allowed_headers": [
      "Authorization",
      "Content-Type",
      "x-bf-vk",
      "X-Request-Id"
    ]
  }
}
```

## Provider-forwarded x-bf-eh-* allowlist

Callers can attach x-bf-eh-* prefixed headers that Bifrost will forward to upstream providers (e.g., to set provider-specific feature flags or trace IDs). In production, set an explicit allowlist for which of these are permitted:

```json theme={null}
{
  "client": {
    "header_filter_config": {
      "allowlist": [
        "x-bf-eh-anthropic-beta",
        "x-bf-eh-anthropic-version",
        "x-bf-eh-x-trace-id"
      ],
      "denylist": [
        "x-bf-eh-cookie",
        "x-bf-eh-proxy-authorization",
        "x-bf-eh-host"
      ]
    }
  }
}
```

The denylist is always enforced even when no allowlist is set - use it for headers that must never leave your perimeter (cookies, proxy auth, host overrides).

## Why both matter

* Reduces the attack surface for header-smuggling and request-splitting bugs.
* Prevents accidental forwarding of internal headers (cookies, session tokens, tracing IDs containing PII) to upstream providers.
* Makes upstream auditing simpler: you know exactly what each provider received and exactly what each caller could send.

If a caller asks you to enable an additional header on either list, treat it as a security review item, not a config tweak.

## 5. Budgets and limits are part of hardening

Treat budgets the same way you treat rate limits and CORS: they are a control, not a nice-to-have. A misconfigured loop in a downstream agent can burn through six figures of provider spend in an afternoon. Wire budgets in before going live, not after the first incident.

> [card] [Budgets & Limits (OSS)](by-subject/bifrost/features/bifrost-features-governance-budget-and-limits.md)
>
> Per-virtual-key budgets, RPM / TPM limits, and reset windows.

> [card] [Advanced Governance (Enterprise)](by-subject/bifrost/enterprise/bifrost-enterprise-advanced-governance.md)
>
> Hierarchical budgets across teams, customers, and business units, layered on top of OSS budgets.

## Hardening checklist

1. OIDC-only user provisioning

IdP-driven, no manual invites.

2. No anonymous inference

Every call presents a virtual key that resolves to scoped provider keys.

3. CORS allowlist set

Specific origins only, no * in production.

4. Header allowlist set

Forward only the headers your callers actually need.

5. Budgets configured before traffic

Both OSS budgets and Enterprise hierarchical budgets where relevant.

6. Audit logs verified

Confirm [Audit Logs](by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md) are flowing before the first real user lands.
