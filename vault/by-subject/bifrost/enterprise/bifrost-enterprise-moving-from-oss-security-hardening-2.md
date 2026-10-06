---
title: "Security hardening: CORS / WebSocket allowlist"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/moving-from-oss/security-hardening.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Security hardening: CORS / WebSocket allowlist."
relates_to: ["bifrost-enterprise-moving-from-oss-security-hardening"]
---

# Security hardening

> Source: https://docs.getbifrost.ai/enterprise/moving-from-oss/security-hardening.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Security hardening: CORS / WebSocket allowlist.

## CORS / WebSocket allowlist

Narrow `allowed_headers` to the minimum your callers actually need - typically `Authorization`, `Content-Type`, a tracing header, and any Bifrost-specific headers documented in [Request Options](/providers/request-options):

```json theme={null}
{
  "client": {
    "allowed_headers": [
      "Authorization",
      "Content-Type",
      "X-Bifrost-Virtual-Key",
      "X-Request-Id"
    ]
  }
}
```

## Provider-forwarded `x-bf-eh-*` allowlist

Callers can attach `x-bf-eh-*` prefixed headers that Bifrost will forward to upstream providers (e.g., to set provider-specific feature flags or trace IDs). In production, set an explicit allowlist for which of these are permitted:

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

The `denylist` is always enforced even when no `allowlist` is set - use it for headers that must never leave your perimeter (cookies, proxy auth, host overrides).

## Why both matter

* Reduces the attack surface for header-smuggling and request-splitting bugs.
* Prevents accidental forwarding of internal headers (cookies, session tokens, tracing IDs containing PII) to upstream providers.
* Makes upstream auditing simpler: you know exactly what each provider received and exactly what each caller could send.

If a caller asks you to enable an additional header on either list, treat it as a security review item, not a config tweak.

## 5. Budgets and limits are part of hardening

Treat budgets the same way you treat rate limits and CORS: they are a control, not a nice-to-have. A misconfigured loop in a downstream agent can burn through six figures of provider spend in an afternoon. Wire budgets in **before** going live, not after the first incident.

<CardGroup cols={2}>
  <Card title="Budgets & Limits (OSS)" icon="dollar-sign" href="/features/governance/budget-and-limits">
    Per-virtual-key budgets, RPM / TPM limits, and reset windows.
  </Card>

  <Card title="Advanced Governance (Enterprise)" icon="shield-check" href="/enterprise/advanced-governance">
    Hierarchical budgets across teams, customers, and business units, layered on top of OSS budgets.
  </Card>
</CardGroup>

## Hardening checklist

<Steps>
  <Step title="OIDC-only user provisioning">
    IdP-driven, no manual invites.
  </Step>

  <Step title="No anonymous inference">
    Every call presents a virtual key that resolves to scoped provider keys.
  </Step>

  <Step title="CORS allowlist set">
    Specific origins only, no `*` in production.
  </Step>

  <Step title="Header allowlist set">
    Forward only the headers your callers actually need.
  </Step>

  <Step title="Budgets configured before traffic">
    Both OSS budgets and Enterprise hierarchical budgets where relevant.
  </Step>

  <Step title="Audit logs verified">
    Confirm [Audit Logs](/enterprise/audit-logs) are flowing before the first real user lands.
  </Step>
</Steps>

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
