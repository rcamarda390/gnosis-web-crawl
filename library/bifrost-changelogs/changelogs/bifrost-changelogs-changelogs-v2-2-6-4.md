---
title: "v2.2.6: 🗄️ Database Migrations (cont. 2)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.6.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.6: 🗄️ Database Migrations (cont. 2)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-6.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-6-3.md
---

# v2.2.6

> Source: https://docs.getbifrost.ai/changelogs/v2.2.6.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.6: 🗄️ Database Migrations (cont. 2).

## 🗄️ Database Migrations (cont. 2)

* \[fix]: The Anthropic raw-body strip no longer copies every message on each request to providers without server-side fallback or prompt-caching scope (Vertex, Bedrock, Azure and others). Byte prefilters skip the fallback-block, cache_control.scope and per-message output_config walks when no message can need them, and the walks use gjson ForEach instead of materialising arrays. A 400-message, 800 KB conversation to Vertex dropped from 4.6 MB allocated and 4.4 ms to 32 B and 2.4 ms per strip [@akshaydeo](https://github.com/akshaydeo)
* \[fix]: A system item that carries both text and a per-message output_config.effort keeps its effort on the hoist and inline fallbacks. The text goes to the top-level system block or an inlined <system-reminder> turn as before, and the override is emitted as a separate effort-only system message, which Anthropic exempts from placement rules [@akshaydeo](https://github.com/akshaydeo)

Framework

1.8.1

* feat: ModelCatalog.GetMaxOutputTokens returns a model's datasheet max\_output\_tokens, memoized per catalog generation (misses included) so a model missing from the sheet no longer pays a full-sheet scan per call
* fix: oauth2\_server\_config.issuer\_url is required when mcp\_server\_auth\_mode is oauth or both; the issuer is never derived from the request Host header
  > [!WARNING]
  >
  > Set oauth2\_server\_config.issuer\_url before upgrading any deployment with MCP OAuth discovery enabled, or config load fails.
* fix: track whether enforce\_auth\_on\_inference was set explicitly so creating the first admin can default inference auth on
* fix: redact secret-bearing alias and Bedrock endpoint values in client config responses
* chore: upgraded core to v1.11.2

compat

0.3.6

## 🗄️ Database Migrations (cont. 3)

* feat: should\_convert\_params now lowers max\_output\_tokens / max\_completion\_tokens / max\_tokens above the model's datasheet max\_output\_tokens to that limit, and keeps reasoning.max\_tokens below the lowered cap
* chore: upgraded core to v1.11.2 and framework to v1.8.1

governance

1.8.6

* chore: upgraded core to v1.11.2 and framework to v1.8.1

jsonparser

1.6.9

* chore: upgraded core to v1.11.2 and framework to v1.8.1

logging

1.8.6

* chore: upgraded core to v1.11.2 and framework to v1.8.1

maxim

1.7.9

* chore: upgraded core to v1.11.2 and framework to v1.8.1

mocker

1.6.9

* chore: upgraded core to v1.11.2 and framework to v1.8.1

modelcatalogresolver

1.1.9

* chore: upgraded core to v1.11.2 and framework to v1.8.1

otel

1.5.9

* chore: upgraded core to v1.11.2 and framework to v1.8.1

prompts

1.1.9

* chore: upgraded core to v1.11.2 and framework to v1.8.1

routing

1.1.6

* chore: upgraded core to v1.11.2 and framework to v1.8.1

semanticcache

1.6.9

* fix: scope cache keys per virtual key so a shared cache\_key or default\_cache\_key never serves one virtual key's response to another; the vk: namespace is reserved and per-request threshold overrides are floored at the configured value and capped at 1.0
  > [!WARNING]
  >
  > Entries written before the upgrade under a virtual key are not reused, so expect a cold cache. Unscoped cache keys starting with vk: are moved to raw:vk:. A per-request threshold can only raise the configured threshold.
* chore: upgraded core to v1.11.2 and framework to v1.8.1

telemetry

1.8.5

* chore: upgraded core to v1.11.2 and framework to v1.8.1
