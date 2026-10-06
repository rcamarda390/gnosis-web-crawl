---
title: "Circuit Breaker: Cooldown"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/circuit-breaker.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Circuit Breaker: Cooldown."
relates_to: ["bifrost-enterprise-circuit-breaker", "bifrost-enterprise-circuit-breaker-2"]
---

# Circuit Breaker

> Source: https://docs.getbifrost.ai/enterprise/circuit-breaker.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Circuit Breaker: Cooldown.

## Cooldown

When the circuit opens, Bifrost blocks the primary provider for a cooldown duration before probing it again.

### Static cooldown

Set `default_cooldown` to a Go duration string. The circuit stays open for exactly this duration:

```json theme={null}
{ "default_cooldown": "30s" }
```

Valid units: `ns`, `us`, `ms`, `s`, `m`, `h`.

### Header-driven cooldown

Some providers return a header telling clients how long to back off. Set `cooldown_header` to read that value (expected in milliseconds):

```json theme={null}
{
  "cooldown_header": "retry-after-ms",
  "default_cooldown": "30s"
}
```

When `retry-after-ms` is present and parsable, Bifrost uses its value as the cooldown. If the header is absent or cannot be parsed, `default_cooldown` is used as the fallback.

***

## Example: Azure PTU → PAYG Spillover

Azure OpenAI Provisioned Throughput Units (PTU) offer predictable latency at fixed capacity. When PTU capacity is exhausted, Azure signals spillover via a response header. This policy detects that signal and routes subsequent requests to a Pay-As-You-Go deployment until the PTU recovers.

```json theme={null}
{
  "circuit_breaker_config": {
    "policies": [
      {
        "name": "azure-gpt4o-ptu-spillover",
        "enabled": true,
        "primary_provider": "azure",
        "primary_model": "gpt-4o-ptu",
        "fallback_provider": "azure",
        "fallback_model": "gpt-4o-paygo",
        "condition": {
          "operator": "OR",
          "signals": [
            {
              "source": "response_header",
              "header_name": "X-Ms-Is-Spilled-Over",
              "header_value": "true"
            }
          ]
        },
        "default_cooldown": "30s"
      }
    ]
  }
}
```

**What happens:**

1. Requests arrive targeting `gpt-4o-ptu` on Azure.
2. When PTU capacity is exhausted, Azure returns `X-Ms-Is-Spilled-Over: true` in the response.
3. Bifrost detects the header, opens the circuit for 30 seconds.
4. All subsequent requests within the cooldown window are transparently rerouted to `gpt-4o-paygo` — no changes required in your application.
5. After 30 seconds, Bifrost probes the PTU deployment again. If spillover is no longer signalled, the circuit closes and PTU traffic resumes.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
