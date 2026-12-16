---
title: "Versioning"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/moving-from-oss/versioning.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Versioning."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-moving-from-oss-versioning-2.md
---

# Versioning

> Source: https://docs.getbifrost.ai/enterprise/moving-from-oss/versioning.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Versioning.

> Why Enterprise and OSS use independent version numbers, and how to find the OSS base each Enterprise release is built on.

Bifrost ships two release trains that share code but not version numbers. Read this page once when you start working with Enterprise - it prevents the single most common version-pinning mistake.

## Two independent tracks

| Track | Version format | Latest example | Cadence | Source of truth |
| - | - | - | - | - |
| OSS | vMAJOR.MINOR.PATCH | v1.5.4 | Patches every 2 - 3 days, minor every 3 - 4 weeks | [OSS release cadence](by-subject/bifrost/general/bifrost-release-cadence.md), [OSS changelogs](https://docs.getbifrost.ai/changelogs/v1.5.4.md) |
| Enterprise | vMAJOR.MINOR.PATCH | v1.4.3 | Same cadence, independent numbering | [Enterprise release cadence](by-subject/bifrost/enterprise/bifrost-enterprise-release-cadence.md), [Enterprise changelogs](https://docs.getbifrost.ai/changelogs/ent-v1.4.3.md) |

Both tracks use the same vX.Y.Z format, but the numbers are on independent counters. There is no digit-for-digit correspondence between Enterprise v1.4.3 and OSS v1.4.3 (or any other version pair). Always qualify the version with "Enterprise" or "OSS" in writing so readers know which track you mean.

> [!NOTE]
>
> The ent- prefix you see in changelog URLs like /changelogs/ent-v1.4.3 is a directory-disambiguation convention only - the changelogs for both tracks share the same /changelogs/ folder, so Enterprise filenames carry the prefix. The version itself is just v1.4.3.

> [!WARNING]
>
> The single most common mistake: assuming Enterprise v1.X.Y rides on OSS v1.X.Y. It does not. Enterprise v1.4.0 is built on OSS v1.5.0. Enterprise v1.4.3 is built on OSS transports/v1.5.4. Always check the Enterprise changelog or migration guide for the OSS base. Never derive it from the Enterprise version number.

## How Enterprise pins its OSS base

Every Enterprise release pins a specific OSS transports/vX.Y.Z version as its base. The OSS base provides the gateway core (request handling, provider implementations, plugin runtime, MCP gateway); Enterprise layers clustering, identity, governance, and audit on top of that exact base.

The pinned OSS base is reported in two authoritative places:

1. Enterprise changelog header. Each [Enterprise changelog](https://docs.getbifrost.ai/changelogs/ent-v1.4.3.md) names the OSS base in its opening paragraph. Look for a phrase like clean OSS base of transports/v1.5.4.
2. Enterprise migration guides. Major-version migration guides like [Enterprise v1.4.0](by-subject/bifrost/enterprise/bifrost-enterprise-migration-guides-v1-4-0.md) state the OSS base explicitly and link to the corresponding [OSS migration guide](by-subject/bifrost/migration-guides/bifrost-migration-guides-v1-5-0.md), so you can apply both layers of breaking changes in one pass.

If you cannot find the OSS base for a given Enterprise version, the changelog is the source of truth - the documentation site is not.

## Reading the docs against the right base

This split affects how you should navigate documentation:

* Provider, plugin, and feature docs. OSS feature docs (e.g. [Virtual Keys](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md), [Routing](by-subject/bifrost/features/bifrost-features-governance-routing.md), [Streaming](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-streaming.md)) describe the current OSS behavior. Whatever OSS base your Enterprise release pins, those features ship in your Enterprise build with the same semantics.
* Breaking changes. Always read the Enterprise migration guide for your target Enterprise version first. It bundles its own breaking changes with the inherited OSS breaking changes from the pinned OSS base. Reading the OSS migration guide standalone misses the Enterprise-specific items and may surface OSS changes that don't apply to the OSS base Enterprise pins.
* Patch decisions. Patches on the Enterprise track ship every 2 - 3 days, but the OSS base usually only moves when a new minor is rebased. A patch on Enterprise v1.4.3 is typically on the same OSS base as Enterprise v1.4.2 unless the changelog explicitly calls out a rebase.
