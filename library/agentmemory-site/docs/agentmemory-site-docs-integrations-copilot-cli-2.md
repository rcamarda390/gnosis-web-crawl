---
title: "GitHub Copilot CLI: VS Code: local agent sessions"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/integrations/copilot-cli.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use GitHub Copilot CLI: VS Code: local agent sessions."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-copilot-cli.md
---

# GitHub Copilot CLI

> Source: https://www.agent-memory.dev/docs/integrations/copilot-cli.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use GitHub Copilot CLI: VS Code: local agent sessions.

## VS Code: local agent sessions

agentmemory connect copilot-cli and the plugin above configure the standalone Copilot CLI only; neither touches VS Code. VS Code currently needs manual MCP and hook configuration for local agent sessions (remote Agent Host sessions have their own hook environment).
Find your global package directory with npm root -g and use /@agentmemory/agentmemory wherever /ABSOLUTE/PACKAGE appears below (a source checkout uses the checkout directory after building it; on Windows use forward slashes in JSON paths or escape backslashes).
Merge this entry into .vscode/mcp.json, preserving any existing servers; VS Code uses servers as the top-level key:
```json .vscode/mcp.json theme={"dark"}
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
```json .github/hooks/agentmemory.json theme={"dark"}
{
"hooks": {
"SessionStart": [
{ "type": "command", "command": "node \"/ABSOLUTE/PACKAGE/plugin/scripts/session-start.mjs\"" }
],
"UserPromptSubmit": [
{ "type": "command", "command": "node \"/ABSOLUTE/PACKAGE/plugin/scripts/prompt-submit.mjs\"" }
],
"PostToolUse": [
{ "type": "command", "command": "node \"/ABSOLUTE/PACKAGE/plugin/scripts/post-tool-use.mjs\"" }
],
"Stop": [
{ "type": "command", "command": "node \"/ABSOLUTE/PACKAGE/plugin/scripts/stop.mjs\"" }
]
}
}
```
Enable chat.useHooks and trust the workspace, then start a new local agent session. This captures prompts and completed tool calls as they happen, with no need to close VS Code or delete a chat; Stop requests a session summary after an agent turn. Add "env": { "AGENTMEMORY\_INJECT\_CONTEXT": "true" } to the SessionStart entry to also inject recalled context: VS Code reads it as hookSpecificOutput.additionalContext, while Copilot CLI reads plain JSON additionalContext.

## VS Code: local agent sessions (cont. 1)

Keep these absolute paths machine-specific, and run the hooks where the package, daemon, and memory data directory are all reachable. If the daemon uses a custom AGENTMEMORY\_DATA\_DIR, pass the same directory to the hooks so offline capture is recovered on restart.

## Troubleshooting

> [accordion] Server wired but tools not listed
>
> Copilot loads mcp-config.json at launch. Run /mcp inside the session or restart the CLI. If COPILOT\_HOME is set, confirm the adapter wrote to $COPILOT\_HOME/mcp-config.json rather than ~/.copilot/; the summary line prints the exact path.
> [accordion] Tools available but nothing captured
>
> That is expected with MCP-only wiring. Install the plugin (copilot plugin install rohitg00/agentmemory:plugin) to get the 11 lifecycle events. On VS Code, confirm .github/hooks/agentmemory.json exists in the workspace and chat.useHooks is enabled; MCP wiring alone never captures there either.
> [accordion] The MCP log says falling back to local InMemoryKV
>
> Check that the daemon is running and Copilot can reach AGENTMEMORY\_URL. Fallback writes go to the shim's separate store, not the daemon. Set AGENTMEMORY\_FORCE\_PROXY=1 in the MCP host environment to require the daemon.
Adapter source: src/cli/connect/copilot-cli.ts. Hook manifest: plugin/hooks/hooks.copilot.json.
