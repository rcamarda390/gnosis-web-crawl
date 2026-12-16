---
title: "Claude Code"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/integrations/claude-code.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Claude Code."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-claude-code-2.md
---

# Claude Code

> Source: https://www.agent-memory.dev/docs/integrations/claude-code.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Claude Code.

> Plugin with 12 hooks and 18 skills, or MCP wiring with a hooks fallback
Two install paths. The plugin is the recommended one: it registers all 12 hooks, 18 skills, and auto-wires the MCP server in one step. The connect path wires MCP through ~/.claude.json and can mirror the same hooks into ~/.claude/settings.json.

## Recommended: plugin install

\*\*1. Start agentmemory\*\*
```bash theme={"dark"}
npx @agentmemory/agentmemory
```
REST comes up on 3111, the viewer on 3113.
\*\*2. Install the plugin inside Claude Code\*\*
```text theme={"dark"}
/plugin marketplace add rohitg00/agentmemory
/plugin install agentmemory
```
The plugin registers 12 hooks and 18 skills, and auto-wires the @agentmemory/mcp stdio shim through its .mcp.json. With the daemon running, the shim lists its [enabled tools](by-subject/agentmemory-site/docs/agentmemory-site-docs-mcp-tools.md).
When you enable the plugin, Claude Code asks for two optional settings: the server URL and the server secret. Leave both empty for a server on this machine.
\*\*3. Restart Claude Code\*\*
Restart, or run /mcp inside a session to pick up the new server.
\*\*4. Verify\*\*
```bash theme={"dark"}
curl -H "Authorization: Bearer $(cat ~/.agentmemory/secret)" http://localhost:3111/agentmemory/health
```
Then run one prompt and open the viewer at http://localhost:3113: the Sessions tab should show a live session with observations.

## Plugin settings

| Setting | Effect |
| - | - |
| agentmemory\_url | Where the hooks and the MCP server reach agentmemory. Leave it empty to use AGENTMEMORY\_URL from your environment when it is set, otherwise http://localhost:3111. A remote server must use https:// |
| agentmemory\_secret | Only needed for a remote server. Claude Code stores it in your system keychain, or in ~/.claude/.credentials.json (readable only by your user) on systems without one. Leave it empty for a local server: the plugin then reads the local server's own secret and never sends it off this machine |
The plugin does not read AGENTMEMORY\_SECRET from your environment. Enter a remote server's secret in the plugin settings. Hooks and the MCP server send events and the secret only to a loopback address or an https:// URL; with a remote http:// URL they send nothing.

## What the plugin records

The hooks record your prompts, tool names, tool inputs and outputs (including results returned by other connectors and MCP servers), the assistant's final replies, and session, subagent, and task events. Everything is stored by the agentmemory server on your machine by default. Nothing goes to an outside AI provider unless you choose one with AGENTMEMORY\_LLM\_PROVIDER or EMBEDDING\_PROVIDER, or opt into the Claude subscription fallback with AGENTMEMORY\_ALLOW\_AGENT\_SDK=true; see [Configuration](by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md). Stored memory is printed back into a session only with AGENTMEMORY\_INJECT\_CONTEXT=true. The [privacy policy](https://agent-memory.dev/privacy) covers storage, retention, and deletion.
