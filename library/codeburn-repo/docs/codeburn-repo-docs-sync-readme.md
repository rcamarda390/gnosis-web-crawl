---
title: "codeburn sync"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/sync/README.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use codeburn sync."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-sync-readme-2.md
---

# codeburn sync

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/sync/README.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use codeburn sync.

Push your AI usage telemetry to a shared backend so teams can track adoption, budgets, and ROI across developers.

Everything stays local-first: codeburn never sends data without your explicit action, and prompts/code are never included.

## Quick Start

```bash
# One-time setup (opens browser for login)
codeburn sync setup https://metrics.your-team.com

# Push recent usage
codeburn sync push

# Check status
codeburn sync status
```

## Commands

### codeburn sync setup <url>

Configures sync with a remote endpoint. Opens your browser for a one-time OIDC login.

```bash
codeburn sync setup https://metrics.your-team.com
```

What happens:
1. Fetches server configuration from <url>/.well-known/codeburn-export.json
2. Opens your browser to the identity provider's login page
3. After login, stores a refresh token securely in your OS keychain
4. Saves the endpoint configuration (no secrets) to ~/.config/codeburn/sync.json

You only need to do this once. The token refreshes silently on every push.

### codeburn sync push

Sends unsent AI usage data to the configured endpoint.

```bash
# Push unsent calls from the last 7 days (default)
codeburn sync push

# Push a larger window
codeburn sync push --since 30d

# Preview what would be sent
codeburn sync push --dry-run

# Also push git attribution (opt-in — see "Git attribution" below)
codeburn sync push --attribution
```

### codeburn sync status

Shows the current sync configuration and authentication state.

```
Endpoint: https://metrics.your-team.com
Traces path: /v1/traces
Issuer: https://auth.your-team.com
Auth: configured
Token storage: keychain
Last sync: 2h ago
```

### codeburn sync logout

Removes stored credentials and revokes the token at the identity provider.

```bash
codeburn sync logout
```

### codeburn sync reset --confirm

Clears the sent-ledger, causing the next push to re-send all data in the window. Use after a backend migration or if you suspect missing data.

```bash
codeburn sync reset --confirm
```

## What Gets Sent

Each AI interaction becomes one OTLP span with these attributes:

| Field | Example | Description |
|---|---|---|
| ai.provider | kiro, cursor, claude | Which AI tool |
| ai.model | claude-sonnet-4-6 | Model used |
| ai.input_tokens | 12500 | Prompt tokens |
| ai.output_tokens | 3200 | Billable output tokens (includes separately billed reasoning where applicable) |
| ai.cost_usd | 0.085 | Estimated cost |
| ai.project | my-app | Project basename, only when backed by an exact provider-recorded working directory; otherwise omitted |
| ai.tools | ["Edit", "Bash"] | Tools invoked |
| ai.speed | standard | Provider-recorded speed tier |
| ai.cost_estimated | true | Whether the cost is an estimate rather than provider-reported |
| ai.cache_read_tokens | 800 | Cache-read tokens, only when the provider recorded a non-zero value |
| ai.cache_write_tokens | 200 | Cache-creation tokens, only when the provider recorded a non-zero value |
| ai.call_count | 3 | Usage spans the span's session contributes in the synced window |
| ai.session_duration_ms | 61000 | First-to-last provider-recorded event time; omitted when either end is missing or unordered |
| ai.subscription_covered | true | Cost covered by a configured plan or proxy path; omitted when the plan/proxy machinery cannot decide |
| ai.work_unit_id | 9f2c… | Pseudonymous work-unit id (the root session's trace id), grouping a session with its delegated children |
| ai.session_role | root, child | The session's relationship to its work unit |
| ai.lineage_evidence | provider-recorded | The evidence class behind the grouping |

A pseudonymous device_id distinguishes your machines without revealing hostnames. Each export batch also carries a codeburn.coverage_through resource attribute: the ISO date your local history is complete through, stamped only when a complete local parse finalized that watermark.
