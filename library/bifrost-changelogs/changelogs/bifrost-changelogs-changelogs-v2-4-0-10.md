---
title: "v2.4.0: 🐙 Closed GitHub Issues (cont. 6)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.4.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.4.0: 🐙 Closed GitHub Issues (cont. 6)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-4-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-4-0-9.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-4-0-11.md
---

# v2.4.0

> Source: https://docs.getbifrost.ai/changelogs/v2.4.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.4.0: 🐙 Closed GitHub Issues (cont. 6).

## 🐙 Closed GitHub Issues (cont. 6)

* feat: relay config store, virtual key relay grants, relay logs (SQL and ClickHouse) and async job settlement
* feat: Warp topics: clustering tables, topic assignment at index time, discovery, labelling, themes, windowed counts with trends, log filters by topic, pending vector deletes, pruning, config.json support and upkeep as a job
* feat: added Azure Blob object storage for logs and skills with connection-string or default Azure identity authentication, JSON/gzip and Parquet support (thanks [@CallumWayve](https://github.com/CallumWayve)!)
* feat: MCP config store persists max protocol versions, discovered resources, prompts and tool details, prompt and resource allow-lists, OAuth issuer bindings and CIMD client ids
* feat: per-provider passthrough allowlist, SageMaker and Azure speech / Voice Live key columns, and Voice Live and per-token video pricing columns
* feat: ClickHouse log store gets user agent mappings, and per-entity rollups read usage in one pass
* feat: model catalog keeps each model's provider-reported creation time
* feat: MiniMax and BytePlus video jobs are settled and priced by the video job sweeper, with Seedance priced by output tokens
* fix: MCP OAuth discovery uses protected resource metadata only when its resource matches the MCP server URL (RFC 9728)
* fix: logstore builds without cgo again (thanks [@jeremym-tanium](https://github.com/jeremym-tanium)!)
* fix: Gemini image models called without the IMAGE response modality (e.g. from Antigravity on /genai) are priced from their image\_generation row instead of logging \$0, output image tokens bill at the image-token rate, and unattributed output tokens on image calls bill at the text rate
* fix: image pricing falls back to per-image or per-pixel rates when reported tokens have no rate
* fix: datasheet sync stores one deterministic price when rows fold onto one key (thanks [@aharshit123456](https://github.com/aharshit123456)!)

## 🐙 Closed GitHub Issues (cont. 7)

* fix: datasheet rows without model\_parameters no longer make compat strip sampling params (thanks [@ege-arhan](https://github.com/ege-arhan)!)
* fix: GitHub Copilot datasheet rows match the github\_copilot provider
* fix: Anthropic advisor iterations are priced at the advisor model's rate
* fix: abandoned oauth\_configs rows from never-completed MCP OAuth installs are swept, an expired credential with no refresh token is marked needs\_reauth, and token and header credential cache evictions reach other processes
* fix: materialized view maintenance is bounded server-side and cancelled on shutdown
* fix: config.json without a classifier keeps the runtime classifier on reload, SQLite client-config writes are serialized, and relay credentials are hashed by reference
* fix: passthrough logs record the served service tier
* chore: upgraded core to v1.14.0

compat

0.5.3

* feat: decision emulation defers to native decisions on vLLM, SGLang, Databricks System One and Azure gpt-6-luna
* chore: upgraded core to v1.14.0 and framework to v1.11.0

governance

1.11.1

* feat: relay calls are checked against the virtual key's relay grants and charged to its virtual key, team and customer budgets
* feat: SageMaker passthrough requests are governed
* feat: MCP prompt and resource reads are governed like tool calls
* fix: models named in server tools (such as the Anthropic advisor tool's model) are checked against the virtual key's model restrictions
* fix: virtual keys sent in the Ocp-Apim-Subscription-Key header by Azure AI Speech clients are resolved
* fix: Databricks key aliases stay unprefixed when a virtual key load balances them
* chore: upgraded core to v1.14.0 and framework to v1.11.0

jsonparser

1.6.14

* chore: upgraded core to v1.14.0 and framework to v1.11.0

logging

1.11.1
