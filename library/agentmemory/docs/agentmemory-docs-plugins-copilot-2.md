---
title: "GitHub Copilot setup and capture: VS Code Copilot: local agent sessions"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/plugins/copilot.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use GitHub Copilot setup and capture: VS Code Copilot: local agent sessions."
relates_to:
  - by-subject/agentmemory/docs/agentmemory-docs-plugins-copilot.md
  - by-subject/agentmemory/docs/agentmemory-docs-plugins-copilot-3.md
---

# GitHub Copilot setup and capture

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/plugins/copilot.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use GitHub Copilot setup and capture: VS Code Copilot: local agent sessions.

## VS Code Copilot: local agent sessions

agentmemory connect copilot-cli configures the standalone CLI, not VS Code. VS Code currently requires manual MCP and hook configuration. These instructions target local agent sessions; remote Agent Host sessions have their own hook environment.

Find the global package directory with npm root -g. In the examples below, replace /ABSOLUTE/PACKAGE with that directory followed by /@agentmemory/agentmemory. For a source checkout, use the checkout directory after building it. On Windows, use forward slashes in JSON paths or escape backslashes.

Merge this entry into .vscode/mcp.json, preserving your existing servers. VS Code uses servers as the top-level key:

```json
{
  "servers": {
    "agentmemory": {
      "type": "stdio",
      "command": "node",
      "args": ["/ABSOLUTE/PACKAGE/plugin/scripts/plugin-bridge.mjs"]
    }
  }
}
```

For automatic capture, create .github/hooks/agentmemory.json in the workspace:

```json
{
  "hooks": {
    "SessionStart": [
      {
        "type": "command",
        "command": "node \"/ABSOLUTE/PACKAGE/plugin/scripts/session-start.mjs\""
      }
    ],
    "UserPromptSubmit": [
      {
        "type": "command",
        "command": "node \"/ABSOLUTE/PACKAGE/plugin/scripts/prompt-submit.mjs\""
      }
    ],
    "PostToolUse": [
      {
        "type": "command",
        "command": "node \"/ABSOLUTE/PACKAGE/plugin/scripts/post-tool-use.mjs\""
      }
    ],
    "Stop": [
      {
        "type": "command",
        "command": "node \"/ABSOLUTE/PACKAGE/plugin/scripts/stop.mjs\""
      }
    ]
  }
}
```

Enable chat.useHooks and trust the workspace, then start a new local agent session. This captures prompts and completed tool calls as they happen; it does not require deleting a chat or closing VS Code. Stop requests session summarization after an agent turn. To inject recalled context, add "env": { "AGENTMEMORY_INJECT_CONTEXT": "true" } to the SessionStart entry.

## VS Code Copilot: local agent sessions (cont. 1)

Keep machine-specific absolute paths local, or adjust them for each machine. The hooks must run where the package, daemon, and memory data directory are accessible. If the daemon uses a custom AGENTMEMORY_DATA_DIR, pass the same directory to the hooks so offline capture is recovered on restart.

## Verify data, not just connectivity

1. Ask Copilot to save a unique synthetic fact with memory_save, then recall it with memory_smart_search in a new session.
2. Ask Copilot to read a small project file. Check memory_sessions for that session and a nonzero observation count. MCP-only setups need explicit saves; they do not automatically capture reads.
3. Run agentmemory capture --json to inspect offline spool records and failed capture delivery. agentmemory capture --drain requests recovery once the service is running.
4. If the MCP log says falling back to local InMemoryKV, check the daemon URL and reachability. Fallback saves go to the shim's separate local store, not the daemon. Set AGENTMEMORY_FORCE_PROXY=1 in the MCP host environment if it should fail instead of falling back.

References: [Copilot plugin configuration](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-plugin-reference), [Copilot hook payloads](https://docs.github.com/en/copilot/reference/hooks-reference), [VS Code local hooks](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-hooks-reference.md), [VS Code hook configuration](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md).
