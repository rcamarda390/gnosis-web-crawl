---
title: "Required Headers: Examples"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/required-headers.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Required Headers: Examples."
relates_to: ["bifrost-features-governance-required-headers"]
---

# Required Headers

> Source: https://docs.getbifrost.ai/features/governance/required-headers.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Required Headers: Examples.

## Examples

### Requiring a tenant header

Configure a single required header to enforce tenant identification:

```json theme={null}
{
  "client": {
    "required_headers": ["X-Tenant-ID"]
  }
}
```

**Valid request:**

```bash theme={null}
curl http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "X-Tenant-ID: tenant-123" \
  -d '{"model": "gpt-4o", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Rejected request** (missing header):

```bash theme={null}
curl http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "gpt-4o", "messages": [{"role": "user", "content": "Hello"}]}'
# → 400: missing required headers: x-tenant-id
```

### Combining with virtual keys

Required headers work alongside virtual key enforcement. When both are configured, the governance plugin checks required headers first, then validates the virtual key:

```json theme={null}
{
  "client": {
    "enforce_auth_on_inference": true,
    "required_headers": ["X-Tenant-ID"]
  }
}
```

A request must include **both** the virtual key header and `X-Tenant-ID` to pass governance.

***

## Next steps

* **[Virtual Keys](./virtual-keys)** - Set up access control with virtual keys
* **[Budget and Limits](./budget-and-limits)** - Configure budgets and rate limits
* **[Routing](./routing)** - Route requests based on headers and other criteria

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
