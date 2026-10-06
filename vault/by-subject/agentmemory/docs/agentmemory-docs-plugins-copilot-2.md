---
title: "GitHub Copilot setup and capture: VS Code Copilot: local agent sessions (cont. 1)"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/HEAD/docs/plugins/copilot.md
last_reviewed: 2026-10-06
verified_against: "agentmemory@007a1a7 (2026-10-06)"
task: "Use GitHub Copilot setup and capture: VS Code Copilot: local agent sessions (cont. 1)."
relates_to: ["agentmemory-docs-plugins-copilot"]
---

# GitHub Copilot setup and capture

> Source: https://github.com/rohitg00/agentmemory/blob/HEAD/docs/plugins/copilot.md · Verified against: agentmemory@007a1a7 (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use GitHub Copilot setup and capture: VS Code Copilot: local agent sessions (cont. 1).

## VS Code Copilot: local agent sessions (cont. 1)

Enable `chat.useHooks` and trust the workspace, then start a new local agent session. This captures prompts and completed tool calls as they happen; it does not require deleting a chat or closing VS Code. `Stop` requests session summarization after an agent turn. To inject recalled context, add `"env": { "AGENTMEMORY_INJECT_CONTEXT": "true" }` to the SessionStart entry.

Keep machine-specific absolute paths local, or adjust them for each machine. The hooks must run where the package, daemon, and memory data directory are accessible. If the daemon uses a custom `AGENTMEMORY_DATA_DIR`, pass the same directory to the hooks so offline capture is recovered on restart.

## Verify data, not just connectivity

1. Ask Copilot to save a unique synthetic fact with `memory_save`, then recall it with `memory_smart_search` in a new session.
2. Ask Copilot to read a small project file. Check `memory_sessions` for that session and a nonzero observation count. MCP-only setups need explicit saves; they do not automatically capture reads.
3. Run `agentmemory capture --json` to inspect offline spool records and failed capture delivery. `agentmemory capture --drain` requests recovery once the service is running.
4. If an older MCP log says `falling back to local InMemoryKV`, check the running daemon and update the MCP configuration. That fallback does not provide durable cross-session memory.

References: [Copilot plugin configuration](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-plugin-reference), [Copilot hook payloads](https://docs.github.com/en/copilot/reference/hooks-reference), [VS Code local hooks](https://code.visualstudio.com/docs/agents/reference/hooks-reference), [VS Code hook configuration](https://code.visualstudio.com/docs/agent-customization/hooks).

## Maintainer checks

After building, `node scripts/plugins/test-copilot-native.mjs` runs the actual Copilot plugin installer and runtime against a local synthetic model and capture server. Set `AGENTMEMORY_TEST_COPILOT` to the client executable and `AGENTMEMORY_TEST_COPILOT_SDK` to that client's bundled `copilot-sdk/index.js`. It uses a temporary home and project, verifies the loaded MCP command and skills, then checks prompt/tool capture and context delivery. It does not require a Copilot account or send project data to a model provider.

To separately verify persistent storage and recovery with the pinned iii engine, build the Codex package with `node scripts/plugins/package-codex.mjs`, then set `AGENTMEMORY_TEST_III` to the engine executable and run `node node_modules/vitest/vitest.mjs run test/codex-live-daemon.test.ts`. That suite exercises both Codex and Copilot configurations.
