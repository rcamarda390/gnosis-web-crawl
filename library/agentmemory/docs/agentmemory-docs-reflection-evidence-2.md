---
title: "Reflection evidence: Test the packaged runtime"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/HEAD/docs/reflection-evidence.md
last_reviewed: 2026-11-25
verified_against: "agentmemory@5c9e2e6 (2026-11-18)"
task: "Use Reflection evidence: Test the packaged runtime."
relates_to:
  - by-subject/agentmemory/docs/agentmemory-docs-reflection-evidence.md
---

# Reflection evidence

> Source: https://github.com/rohitg00/agentmemory/blob/HEAD/docs/reflection-evidence.md · Verified against: agentmemory@5c9e2e6 (2026-11-18) · Last reviewed: 2026-11-25 · Task: Use Reflection evidence: Test the packaged runtime.

## Test the packaged runtime

```sh
node scripts/release-gate/reflection.mjs
```

The gate builds and packs the project, installs the tarball into a clean prefix, and starts the installed CLI with an isolated home, generated local secret, and pinned iii engine. Run the standard release gate first to cache the engine, or set AGENTMEMORY_GATE_ENGINE to the matching binary.

To validate an existing artifact:

```sh
node scripts/release-gate/reflection.mjs --tarball /path/to/package.tgz --out /path/to/receipts
```

The deterministic local model supplies accepted, forged, repeated, missing, excessive, and malformed citations. It checks bounded evidence selection, oversized model output, count validation, large legacy result refusal and MCP escaping overhead. The gate also updates a cited fact through the import API while generation is in progress and verifies that the stale result is rejected. It exercises REST, daemon MCP, and the packed standalone MCP bridge; verifies project-specific storage identities and reinforcement; and confirms citations survive daemon restart. It also verifies provider failure reporting and checks that installed package files remain unchanged.

summary.json, wire.json, and model-requests.json record the results and synthetic traffic. Temporary runtime state is removed unless --keep is specified. The gate stops only the processes it started. It uses no external model credentials and evaluates the runtime contract rather than model reasoning quality.
