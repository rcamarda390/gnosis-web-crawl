---
title: "Source of Truth & Reconciliation: Recommended Use"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/source-of-truth.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Source of Truth & Reconciliation: Recommended Use."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-source-of-truth.md
---

# Source of Truth & Reconciliation

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/source-of-truth.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Source of Truth & Reconciliation: Recommended Use.

## Recommended Use

| Goal | Recommended setup |
| - | - |
| Interactive single-node gateway | Omit config.json, or use config.json with a config store and default split mode |
| Bootstrap from file, then allow UI/API edits | DB-backed config store, explicit or default, with source_of_truth: "split" |
| Strict GitOps over selected sections | DB-backed config store, explicit or default, plus source_of_truth: "config.json" and only the sections you intend to own |
| File-only OSS multinode deployment | config_store.enabled: false with a shared config.json |

For DB-backed deployments, prefer split unless you explicitly want restarts to revert UI/API changes back to config.json.
