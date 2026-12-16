---
title: "OpenCode"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/integrations/opencode.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use OpenCode."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-opencode-2.md
---

# OpenCode

> Source: https://www.agent-memory.dev/docs/integrations/opencode.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OpenCode.

> MCP wiring plus a capture plugin covering OpenCode 1.x and 2.x

OpenCode gets two layers: MCP wiring through connect, and a bundled capture plugin that observes the full session lifecycle and injects memory context directly into the system prompt.

## Setup

1. Start agentmemory

```bash theme={"dark"}
npx @agentmemory/agentmemory
```

2. Wire MCP

```bash theme={"dark"}
npx @agentmemory/agentmemory connect opencode
```

The adapter detects ~/.config/opencode/, backs up the config, writes the entry below, and verifies it after writing.

3. Install the capture plugin

Copy the bundled plugin into OpenCode's auto-loaded plugins directory. That is the whole install; OpenCode loads every file there on startup, so there is nothing to register:

```bash theme={"dark"}
mkdir -p ~/.config/opencode/plugins
cp plugin/opencode/agentmemory-capture.ts ~/.config/opencode/plugins/
```

> [!WARNING]
>
> Do not also list the file under plugin (OpenCode 1.x) or plugins (2.x) in opencode.json. Doing both registers the plugin twice and captures every event twice. Use the config key only if you keep the plugin file somewhere other than ~/.config/opencode/plugins/.

Optionally add the slash commands:

```bash theme={"dark"}
mkdir -p ~/.config/opencode/commands
cp plugin/opencode/commands/recall.md ~/.config/opencode/commands/
cp plugin/opencode/commands/remember.md ~/.config/opencode/commands/
```

4. Restart OpenCode

Restart OpenCode or open a new session. The plugin auto-captures from the first turn.

5. Verify

Confirm the MCP server handshake first:

```bash theme={"dark"}
opencode mcp list
```

It should show ✓ agentmemory connected. Then run one prompt, open http://localhost:3113 and check the Sessions tab, or:

```bash theme={"dark"}
curl -X POST http://localhost:3111/agentmemory/smart-search \
  -H "Authorization: Bearer $(cat ~/.agentmemory/secret)" \
  -H 'Content-Type: application/json' \
  -d '{"query": "your prompt topic"}'
```

## What connect writes

OpenCode does not use the standard mcpServers envelope. Its config is a top-level mcp key whose entries carry type, command as an array, and enabled:

```json ~/.config/opencode/opencode.json theme={"dark"}
{
  "mcp": {
    "agentmemory": {
      "type": "local",
      "command": ["npx", "-y", "@agentmemory/mcp"],
      "enabled": true
    }
  }
}
```

> [!NOTE]
>
> The entry deliberately carries no environment block. OpenCode does not expand shell-style ${VAR:-default} values, so writing them would override your real shell AGENTMEMORY_URL with an unexpanded literal. The stdio child inherits the shell environment, and the shim defaults unset vars (URL to localhost:3111, no secret, all tools).

connect also writes a memory-usage guideline block into ~/.config/opencode/AGENTS.md so the agent proactively calls the memory tools. Skip that with --no-guidelines.

## OpenCode 1.x and 2.x

One file, plugin/opencode/agentmemory-capture.ts, serves both plugin APIs; the install step above is the same either way. OpenCode 2 replaced the 1.x Hooks-object plugin shape: the default export now needs an id plus a setup(ctx), with hooks registered on the domain that owns the operation instead of a flat hooks object. The file default-exports both entries, and each OpenCode major version only reads the one it understands:

```ts theme={"dark"}
export default {
  id: "agentmemory-capture",
  setup: v2Setup,   // OpenCode 2.x
  server: v1Hooks,  // OpenCode 1.x
}
```

Checked in live sessions on OpenCode 2.0.24, 1.18.34, and 1.17.10.
