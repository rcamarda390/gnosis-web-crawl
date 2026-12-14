---
title: "Warp"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/warp.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Warp."
relates_to:
  - by-subject/bifrost/features/bifrost-features-warp-2.md
---

# Warp

> Source: https://docs.getbifrost.ai/features/warp.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Warp.

> Ask questions about your gateway's logs, spend, latency, and governance in plain language, from inside the Bifrost dashboard.

## Overview

Warp is an agent built into the Bifrost dashboard. You ask it a question about your deployment, such as "Who are my top 5 users by cost this week?", and it answers from your own data. It reads that data through a fixed set of read-only tools: request logs, metrics, usage rankings, model performance, request traces, and virtual key limits.

Warp runs on a model you choose, separate from the providers your gateway serves. Its own model calls go through Bifrost like any other request. They are logged, priced, and governed under the app name Warp, so you can always see what Warp costs.

Key features:

* Answers from live telemetry - Warp looks up costs, error rates, latency percentiles, and usage rankings, so the numbers come from your logs.
* Semantic log search - Warp finds conversations by meaning ("requests where users asked about refunds") using an embedding index of your logs.
* Inline charts and log links - Answers can include line and bar charts and links that open the matching rows on the Logs page.
* Clarifying questions - When a question is ambiguous, Warp asks a multiple-choice question instead of guessing.
* Read-only and scoped - Warp cannot change configuration. It reads only the data the person asking is allowed to see.

> [!NOTE]
>
> Warp is in alpha. Its settings and behavior may change between releases.

## Requirements

Warp answers questions only when all of the following are in place:

| Requirement | Why | Where to set it up |
| - | - | - |
| The warp feature flag is on | Gates the Warp API, the dashboard panel, and log indexing. On by default in OSS, off by default in Enterprise. | Enable the feature flag |
| A logs store | Warp's tools read from the logs store. Without one, the Warp launcher is hidden. | [Built-in observability](by-subject/bifrost/features/bifrost-features-observability-default.md) |
| A vector store | Holds the embedding index used for semantic log search. Warp cannot be enabled without one. | [Vector store](by-subject/bifrost/architecture/bifrost-architecture-framework-vector-store.md) |
| A provider for the agent model | Runs Warp's agent loop. It must already be configured in Bifrost. | [Provider configuration](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration.md) |
| A provider for the embedding model | Embeds logs for semantic search. It can be the same provider as the agent model. | [Provider configuration](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration.md) |
| A virtual key for Warp, only when inference auth is enforced | With enforce_auth_on_inference on, a model call needs a credential, and the local admin's dashboard sign-in is not one. Without Warp's own key, the local admin (and anyone on a deployment without an identity provider) gets virtual key is required. Signed-in users don't need it. | Warp's virtual key |

## Enable the feature flag

The warp flag is the master switch. While it is off, every /api/warp route returns 404, new logs are not indexed for Warp, and the dashboard hides the launcher, chat panel, and settings page. Turning the flag on does not make Warp answer anything yet. You still need to configure it.

> [tab] Web UI
>
> 1. Go to Settings > Feature Flags.
> 2. Turn on Warp.
>
> If the flag is set in config.json, it shows as locked here and can only be changed in the file.

> [tab] API
>
> ```bash theme={null}
> curl -X PUT http://localhost:8080/api/feature-flags/warp \
>   -H "Content-Type: application/json" \
>   -d '{
>     "enabled": true
>   }'
> ```

> [tab] config.json
>
> ```json theme={null}
> {
>   "feature_flags": {
>     "flags": {
>       "warp": {
>         "enabled": true
>       }
>     }
>   }
> }
> ```
>
> enabled accepts a boolean, a literal string ("true", "false", "1", "0", "yes", "no", "on", "off"), or "env.NAME" to read the value from an environment variable. A flag set here is locked in the UI.
