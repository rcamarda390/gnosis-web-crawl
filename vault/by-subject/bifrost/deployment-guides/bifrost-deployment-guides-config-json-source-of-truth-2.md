---
title: "Source of Truth & Reconciliation: Missing vs Empty Sections"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/source-of-truth.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Source of Truth & Reconciliation: Missing vs Empty Sections."
relates_to: ["bifrost-deployment-guides-config-json-source-of-truth"]
---

# Source of Truth & Reconciliation

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/source-of-truth.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Source of Truth & Reconciliation: Missing vs Empty Sections.

## Missing vs Empty Sections

In split mode, missing sections are left alone. Authoritative mode is stricter: a missing section is not the same as an empty section.

This leaves stored plugins untouched:

```json theme={null}
{
  "source_of_truth": "config.json"
}
```

This makes the `plugins` section authoritative and empty, so DB-only plugins are removed:

```json theme={null}
{
  "source_of_truth": "config.json",
  "plugins": []
}
```

The same pattern applies to other supported top-level sections such as `providers`, `mcp`, and governance sub-sections.

<Warning>
  Before using `source_of_truth: "config.json"` in production, check whether your file contains empty arrays or empty objects for sections you do not intend to prune.
</Warning>

***

## Recommended Use

| Goal | Recommended setup |
| - | - |
| Interactive single-node gateway | Omit `config.json`, or use `config.json` with a config store and default `split` mode |
| Bootstrap from file, then allow UI/API edits | DB-backed config store, explicit or default, with `source_of_truth: "split"` |
| Strict GitOps over selected sections | DB-backed config store, explicit or default, plus `source_of_truth: "config.json"` and only the sections you intend to own |
| File-only OSS multinode deployment | `config_store.enabled: false` with a shared `config.json` |

For DB-backed deployments, prefer `split` unless you explicitly want restarts to revert UI/API changes back to `config.json`.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
