---
title: "v2.2.5"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.5.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.5."
relates_to:
---

# v2.2.5

> Source: https://docs.getbifrost.ai/changelogs/v2.2.5.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.5.

> v2.2.5 changelog - 2026-10-02

> [tab] NPX
>
> ```bash theme={null}
> npx -y @maximhq/bifrost --transport-version v2.2.5
> ```

> [tab] Docker
>
> ```bash theme={null}
> docker pull maximhq/bifrost:v2.2.5
> docker run -p 8080:8080 maximhq/bifrost:v2.2.5
> ```

Bifrost(HTTP)

2.2.5

> [!WARNING]
>
> Upgrade recommended for all deployments with authentication enabled. v2.2.5 fixes an authentication bypass where percent-encoded path traversal (for example ..%2F) could reach protected API endpoints without credentials.
> Earlier versions are affected. Upgrade, then restrict management ports to trusted networks.

## ✨ Features

* First-Time Setup Token - New installs now require a setup token before the initial dashboard setup can be completed, so a fresh instance is no longer open to anyone who can reach it
* Long-Context Fast Tier Pricing - Added ultrafast and priority above-272k pricing columns so fast-tier requests over 272k tokens, including cache writes, bill at the published long-context rates

## 🐞 Fixed

* Route parsing bug fix - Auth whitelist and temp-token scope checks fixes fasthttp routing bug
* Code Mode Auto-Execute Allow List - tools_to_execute and tools_to_auto_execute are now enforced at invocation time inside code mode, so indirect calls like getattr(server, name)(...) or a plugin tool rename cannot bypass them. Approved runs through /v1/mcp/tool/execute are bound only by tools_to_execute
* OpenAI service\_tier Fast Billing - Requests with service_tier fast now bill at the priority rates, and the tier is echoed back to clients
* Gemini to OpenAI Fallback - Fallbacks from Gemini to OpenAI Responses now strip fields OpenAI rejects: item status, generated reasoning and function output IDs, function output name, and content signatures
* Guardrail Redaction Alignment - Anthropic raw transform targets now match normalized guardrail ordinals when billing headers or MCP blocks are present, so redaction hits the right fields

## 🗄️ Database Migrations

* add\_ultrafast\_above\_272k\_pricing\_columns - Adds ultrafast above-272k pricing columns to the model pricing table. Reversible: rollback drops the added columns. Nullable additions, safe for rolling deploys.
* add\_priority\_above\_272k\_cache\_creation\_pricing\_column - Adds the priority above-272k cache creation pricing column. Reversible: rollback drops the added column. Nullable addition, safe for rolling deploys.

Core

1.11.1

* fix: bill openai service\_tier fast at the priority rates and echo it to clients
* fix: enforce tools\_to\_execute and tools\_to\_auto\_execute at invocation time in code mode
* fix: strip Gemini-only fields when falling back from Gemini to OpenAI Responses
* fix: use the raw request path for auth checks and tidy SSRF helper formatting

Framework

1.8.0

* feat: add ultrafast and priority above-272k pricing columns and bill long-context fast-tier requests at the published rates
* fix: bill openai service\_tier fast at the priority rates
* chore: upgraded core to v1.11.1

compat

0.3.5

* chore: upgraded core to v1.11.1 and framework to v1.8.0

governance

1.8.5

* chore: upgraded core to v1.11.1 and framework to v1.8.0

jsonparser

1.6.8

* chore: upgraded core to v1.11.1 and framework to v1.8.0

logging

1.8.5

* chore: upgraded core to v1.11.1 and framework to v1.8.0

maxim

1.7.8

* chore: upgraded core to v1.11.1 and framework to v1.8.0

mocker

1.6.8

* chore: upgraded core to v1.11.1 and framework to v1.8.0

modelcatalogresolver

1.1.8

* chore: upgraded core to v1.11.1 and framework to v1.8.0

otel

1.5.8

* chore: upgraded core to v1.11.1 and framework to v1.8.0

prompts

1.1.8

* chore: upgraded core to v1.11.1 and framework to v1.8.0

routing

1.1.5

* chore: upgraded core to v1.11.1 and framework to v1.8.0

semanticcache

1.6.8

* chore: upgraded core to v1.11.1 and framework to v1.8.0

telemetry

1.8.4

* chore: upgraded core to v1.11.1 and framework to v1.8.0
