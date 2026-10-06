---
title: "Versioning: Concrete mapping (snapshot)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/moving-from-oss/versioning.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Versioning: Concrete mapping (snapshot)."
relates_to: ["bifrost-enterprise-moving-from-oss-versioning"]
---

# Versioning

> Source: https://docs.getbifrost.ai/enterprise/moving-from-oss/versioning.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Versioning: Concrete mapping (snapshot).

## Concrete mapping (snapshot)

| Enterprise version | Built on OSS |
| - | - |
| `v1.4.3` | `transports/v1.5.4` |
| `v1.4.2` | `transports/v1.5.x` (see changelog) |
| `v1.4.0` | `v1.5.0` |
| `v1.3.x` | OSS `v1.4.x` series |

This table goes out of date the moment a new Enterprise release ships. Use the [Enterprise changelogs](/changelogs/ent-v1.4.3) as the live source of truth.

## How to pin versions safely

* **Pin the Enterprise version**, not the OSS version. Pinning OSS does not pin Enterprise; pinning Enterprise transitively pins the OSS base it was built against.
* **Pin the Helm chart version**, not just the image tag. The chart constrains image, schema, and config compatibility together.
* **Don't mix bases.** Running OSS images alongside Enterprise images in the same cluster is unsupported, even if the OSS version "looks like" the Enterprise base. The Enterprise base is a clean cut of the OSS transports module at a specific commit; it is not interchangeable with the standalone OSS image at the same version tag.

## Quick reference

* **I have Enterprise `v1.X.Y` - what OSS base does it use?** Read the [Enterprise changelog](/changelogs/ent-v1.4.3) for that version.
* **A teammate on OSS asked about feature X - is it in my Enterprise?** Yes. Every OSS feature ships in Enterprise. Cadence may differ by a release.
* **I see a breaking change in OSS - does it affect my Enterprise?** Only when the next Enterprise release rebases onto that OSS version. The [Enterprise migration guide](/enterprise/migration-guides/v1.4.0) for that target version lists every inherited OSS breaking change alongside Enterprise-specific ones.
* **I'm pinning in CI - what should I pin?** The Enterprise Helm chart version (preferred) or the Enterprise image tag. Do not pin the OSS image when you intend to run Enterprise.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
