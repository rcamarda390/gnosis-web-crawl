---
title: "Raising a Pull Request: Examples of Good Commits"
category: contributing
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/contributing/raising-a-pr.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Raising a Pull Request: Examples of Good Commits."
relates_to:
  - by-subject/bifrost/contributing/bifrost-contributing-raising-a-pr.md
  - by-subject/bifrost/contributing/bifrost-contributing-raising-a-pr-3.md
---

# Raising a Pull Request

> Source: https://docs.getbifrost.ai/contributing/raising-a-pr.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Raising a Pull Request: Examples of Good Commits.

## Examples of Good Commits

### Example 1: Provider Fix

```
[fix]: OpenAI provider - handle streaming response errors correctly

Previously, streaming responses would sometimes fail with
"context deadline exceeded" error when network latency exceeded
timeout threshold.

Changes:
- core/providers/openai/openai.go - Add dynamic timeout
- core/providers/anthropic/anthropic.go - Align timeout logic
- tests/ - Add regression tests

Affected packages:
- core/providers/
- core/bifrost.go (minor type update)
```

### Example 2: Plugin Development

```
[feat]: Add rate limiting to governance plugin

Introduces token bucket algorithm for per-customer rate limiting.
Allows fine-grained control over request throughput.

Changes:
- plugins/governance/ratelimit/ - New package with core logic
- plugins/governance/main.go - Register rate limiter
- transports/bifrost-http/middleware.go - Apply rate limit checks
- docs/features/governance.mdx - Add usage documentation

Benefits:
- Prevents request storms
- Fair resource allocation
- Configurable per-customer
```

### Example 3: Core Refactoring

```
[refactor]: Simplify model caching to reduce complexity

Consolidate three separate caching layers into unified approach.
No behavior change - internal improvement only.

Changes:
- core/models.go - Unified cache implementation
- core/cache/ - Remove legacy cache package
- tests/ - Update cache tests

Affected packages:
- core/ (main change)
- plugins/ (minor - cache API unchanged)
```

## Need Help?

* 📚 See [Code Conventions](by-subject/bifrost/contributing/bifrost-contributing-code-conventions.md) for style guidelines
* 🏗️ Check [Architecture Docs](by-subject/bifrost/general/bifrost-architecture.md) to understand the codebase structure
* 💬 Ask in [Discord](https://discord.gg/exN5KAydbU) if unsure about the process
* ❓ Refer to the Changelog Review Checklist above before submitting
