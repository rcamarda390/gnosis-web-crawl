---
title: "GitHub Copilot setup and capture: Maintainer checks"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/plugins/copilot.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use GitHub Copilot setup and capture: Maintainer checks."
relates_to:
  - by-subject/agentmemory/docs/agentmemory-docs-plugins-copilot.md
  - by-subject/agentmemory/docs/agentmemory-docs-plugins-copilot-2.md
---

# GitHub Copilot setup and capture

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/plugins/copilot.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use GitHub Copilot setup and capture: Maintainer checks.

## Maintainer checks

After building, node scripts/plugins/test-copilot-native.mjs runs the actual Copilot plugin installer and runtime against a local synthetic model and capture server. Set AGENTMEMORY_TEST_COPILOT to the client executable and AGENTMEMORY_TEST_COPILOT_SDK to that client's bundled copilot-sdk/index.js. It uses a temporary home and project, verifies the loaded MCP command and skills, then checks prompt/tool capture and context delivery. It does not require a Copilot account or send project data to a model provider.

To separately verify persistent storage and recovery with the pinned iii engine, build the Codex package with node scripts/plugins/package-codex.mjs, then set AGENTMEMORY_TEST_III to the engine executable and run node node_modules/vitest/vitest.mjs run test/codex-live-daemon.test.ts. That suite exercises both Codex and Copilot configurations.
