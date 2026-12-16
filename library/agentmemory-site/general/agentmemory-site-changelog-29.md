---
title: "Changelog: v0.9.26"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/changelog
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Changelog: v0.9.26."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-changelog.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-28.md
---

# Changelog

> Source: https://www.agent-memory.dev/changelog · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Changelog: v0.9.26.

## [v0.9.26](https://www.agent-memory.dev/changelog\#v0.9.26)

Jun 3, 2026

Hotfix on top of v0.9.25. The first-run boot crashed for users without a persisted index because the load path didn't handle undefined returns from iii-state adapters.

### Fixed

- First boot crash: TypeError: Cannot read properties of undefined (reading 'v') ( [#797](https://github.com/rohitg00/agentmemory/issues/797)). The sharded index load path (loadShardedData) checked manifest.value !== null before forwarding to loadManifestData. Some iii-state adapters return undefined (not null) for a missing key, so undefined !== null was true and loadManifestData(undefined, ...) immediately threw on manifest.v. Now treats both null and undefined (plus non-object values) as "no manifest" and falls through to the legacy load path. Self-healing: the next debounced save rebuilds a fresh manifest, so the crash was already cosmetic for ongoing operation — but it scared every fresh upgrader. Tests cover both undefined and wrong-shape manifest rows.

[All releases on GitHub](https://github.com/rohitg00/agentmemory/releases)
