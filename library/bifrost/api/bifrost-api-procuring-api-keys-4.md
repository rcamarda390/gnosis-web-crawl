---
title: "Creating API Keys: Management API Endpoints (cont. 5)"
category: api
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/api/procuring-api-keys.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai snapshot 2026-12-16"
task: "Use Creating API Keys: Management API Endpoints (cont. 5)."
relates_to:
  - by-subject/bifrost/api/bifrost-api-procuring-api-keys.md
  - by-subject/bifrost/api/bifrost-api-procuring-api-keys-3.md
---

# Creating API Keys

> Source: https://docs.getbifrost.ai/api/procuring-api-keys.md · Verified against: docs.getbifrost.ai snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Creating API Keys: Management API Endpoints (cont. 5).

## Management API Endpoints (cont. 5)

| Area | Endpoint patterns |
| - | - |
| Skills | /api/skills, /api/skills/{id}, /api/skills/{id}/versions, /api/skills/{id}/shift-version, /api/skills/all/version, /api/skills/files/upload, /api/skills/files/orphans |
| Cache | /api/cache/clear/{cacheId}, /api/cache/clear-by-key/{cacheKey} |
| Circuit breaker | /api/circuit-breaker/policies, /api/circuit-breaker/policies/{name}, /api/circuit-breaker/state |
| Audit logs | /api/governance/audit-logs, /api/governance/audit-logs/{id}, /api/governance/audit-logs/filterdata, /api/governance/audit-logs/export, /api/governance/audit-logs/{id}/verify |
| Audit logs (deprecated aliases) | /api/audit-logs, /api/audit-logs/{id}, /api/audit-logs/filterdata, /api/audit-logs/export, /api/audit-logs/{id}/verify |
| Webhooks | /api/webhooks, /api/webhooks/{id}, /api/webhooks/{id}/deliveries, /api/webhooks/{id}/rotate-secret, /api/webhooks/{id}/test, /api/webhooks/deliveries/{id}/redeliver |
| API keys | /api/api-keys, /api/api-keys/{id} |
| Session and vault operations | /api/session/logout, /api/session/ws-ticket, /api/vault/flush-cache |
