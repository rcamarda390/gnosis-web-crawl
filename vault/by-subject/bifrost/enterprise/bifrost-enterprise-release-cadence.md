---
title: "Release Cadence"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/release-cadence.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Release Cadence."
relates_to: []
---

# Release Cadence

> Source: https://docs.getbifrost.ai/enterprise/release-cadence.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Release Cadence.

> How Bifrost Enterprise releases are versioned and shipped

Bifrost Enterprise follows standard [semantic versioning](https://semver.org/) (`MAJOR.MINOR.PATCH`) on top of the OSS base. The cadence below describes when each release type ships, what it typically contains, and how to decide whether you need to upgrade.

## Cadence at a glance

| Release type | Frequency | Typical contents |
| - | - | - |
| **Patch** (`x.y.Z`) | Every 2 - 3 days | Bug fixes, CVE fixes, small feature previews |
| **Minor** (`x.Y.0`) | Every 3 - 4 weeks | Rollup of the period's patches plus new non-breaking features |
| **Major** (`X.0.0`) | When breaking changes land | Breaking API/schema changes, large architectural cuts |

## Patch releases

Patch versions ship every 2 - 3 days. A patch may include:

* Bug fixes
* CVE / security patches
* Small feature previews (gated behind config flags where applicable)

Each patch is independently installable, but every patch is also rolled into the next minor release, so deployments on the 3 - 4 week cadence pick them all up automatically.

## Minor releases

A minor version is cut **once every 3 - 4 weeks**. It consolidates every patch released since the previous minor, alongside any new non-breaking features that landed in that window. Picking up the latest minor gives you everything from the intervening patches in a single deploy.

## Major releases

Major versions are reserved for **breaking changes** or **major architectural cuts** (cluster transport changes, schema migrations, IdP behavior changes, etc.). Each major release is paired with a [migration guide](/enterprise/migration-guides/v1.4.0) listing every breaking change with before/after examples and a step-by-step checklist.

## Do you need to upgrade every release?

**No.** Patch and minor releases are cumulative, so skipping intermediate versions is safe - you can stay on whichever release line matches your deployment cadence.

**Upgrade immediately only when the release notes explicitly say so.** That signal is reserved for high-severity CVEs, data-correctness fixes, or production-impacting regressions. Everything else can ride the regular cadence.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
