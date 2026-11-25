---
title: "CodeBurn Architecture: Model rows and billing routes (src/models.ts)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/architecture.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use CodeBurn Architecture: Model rows and billing routes (src/models.ts)."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-architecture.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-architecture-4.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-architecture-6.md
---

# CodeBurn Architecture

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/architecture.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use CodeBurn Architecture: Model rows and billing routes (src/models.ts).

## Model rows and billing routes (src/models.ts)

Every report keys a model row on modelRowKey(model, route), never on the raw id and never on getShortModelName directly. The key is the model's short name plus, when the call was billed through a door other than the vendor's own API, the door's label: Haiku 4.5, Haiku 4.5 (Bedrock), Haiku 4.5 (Bedrock us), north-mini-code:free (OpenRouter). One SKU through one door is one row; the same key is used by parser.ts (modelBreakdown), day-aggregator.ts (day.models, since daily cache v33), usage-aggregator.ts, menubar-json.ts, model-breakdown.ts, models-report.ts and every renderer, so the surfaces cannot disagree about what one row is. models-report.ts folds on the alias-resolved id plus that same row-key suffix, never on the route id, so two doors sharing one label land on one row instead of two the reader cannot tell apart. The key is idempotent: a pre-v33 daily row keyed by display name re-keys to itself. One surface is deliberately outside this: the desktop Trend timeline (granular-history.ts) still keys on the raw model id.

A route is the door, and it has two sources feeding one route field on the call (ParsedProviderCall → ParsedApiCall → CachedCall):

- the model id, when the door renames the model. getModelRoute(id) recognises Bedrock's <vendor>.<model>[-vN:M] with an optional cross-region profile prefix (us., eu., global., …) for the vendors with coding sessions on disk (anthropic, openai). The profile is a dearer SKU and stays a distinct row (the (Bedrock us) variant).
- the provider's own endpoint field, when it does not. routeFromProviderField(value) maps Hermes' billing_provider and OpenCode's providerID: bedrock, exact amazon-bedrock, exact openrouter, and exact google-vertex / google-vertex-anthropic become registered routes; direct doors (anthropic, openai, …) map to nothing, because the unsuffixed row *is* the direct row. Only doors with usage-bearing sessions on disk are registered, the same rule the id shapes follow.

## Model rows and billing routes (src/models.ts) (cont. 1)

A call can also carry an optional billing mode: metered for a provider-recorded actual charge or a registered metered route, and subscription only when the provider records that the usage was included. Absence stays unknown; neither provider name, model name, calculated cost, nor plan ownership fills it. models, sessions, export, and audit expose call-level --route and --billing filters. --route direct is the complement of registered routes and therefore includes unknown doors. Filtered work-unit grouping is rejected rather than inferring a missing root; durable today/status and payload filtering wait for a cache schema that preserves this dimension.

Pricing never consults the route or billing mode. getModelCosts runs on the raw id, and LiteLLM already carries the routed rows, so selection and grouping never change what a call costs.

## macOS Menubar (mac/)

Swift package (mac/Package.swift), targets macOS 14, strict concurrency on. Layout under mac/Sources/CodeBurnMenubar/:

- CodeBurnApp.swift boots the SwiftUI App and the NSStatusItem.
- AppStore.swift is the single source of truth for UI state.
- Data/ holds models, the CLI client, credential stores, and subscription services.
  - DataClient.swift spawns the CLI and decodes MenubarPayload. See file-level comment for why we never route through /bin/zsh -c.
  - MenubarPayload.swift mirrors the JSON the CLI emits; keep it in sync with src/menubar-json.ts.
- Security/CodeburnCLI.swift resolves the CLI binary (env override CODEBURN_BIN, fallback codeburn), validates each argv entry against an allowlist regex, and augments PATH for Homebrew and npm-global installs. The Process is launched via /usr/bin/env, never via a shell.
- Theme/ holds color and typography constants and the dark/light state.
- Views/ are the SwiftUI components rendered inside NSPopover.

Tests live in mac/Tests/CodeBurnMenubarTests/ (currently CapacityEstimatorTests.swift).

The build artifact is a zipped .app bundle produced by mac/Scripts/package-app.sh. See RELEASING.md for how the GitHub Actions workflow uses it.
