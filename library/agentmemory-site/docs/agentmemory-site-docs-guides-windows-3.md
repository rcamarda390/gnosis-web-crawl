---
title: "Windows setup: Manual setup: Antigravity"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/guides/windows.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Windows setup: Manual setup: Antigravity."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-windows.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-windows-2.md
---

# Windows setup

> Source: https://www.agent-memory.dev/docs/guides/windows.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Windows setup: Manual setup: Antigravity.

## Manual setup: Antigravity

Antigravity runs hook commands without a shell, so a hook path with a space never runs. On Windows the global npm folder is under your user profile, and a user name with a space puts a space in every hook path. When connect antigravity --with-hooks cannot find a path without spaces, it installs no hooks. MCP still works. Capture through Antigravity hooks on native Windows is not verified by the project, so check the result in the viewer.

MCP server. Add this entry to %USERPROFILE%\.gemini\config\mcp_config.json. It is the entry that connect antigravity writes:

```json %USERPROFILE%.gemini\config\mcp_config.json theme={"dark"}
{
  "mcpServers": {
    "agentmemory": {
      "command": "npx",
      "args": ["-y", "@agentmemory/mcp"],
      "env": {}
    }
  }
}
```

With MCP only, nothing is saved until the agent calls a tool such as memory_save. See [MCP only or hooks](by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-capture-modes.md).

Hooks. The hook scripts come from the installed package. You do not download them separately.

1. Find the plugin folder: run npm root -g. The folder is <that path>\@agentmemory\agentmemory\plugin.

2. If that path has a space, copy the folder to a path without spaces:

   ```powershell theme={"dark"}
   Copy-Item -Recurse "$(npm root -g)\@agentmemory\agentmemory\plugin" C:\agentmemory\plugin
   ```

3. Open the bundled manifest plugin\hooks\hooks.antigravity.json. Copy its agentmemory bundle into %USERPROFILE%\.gemini\config\hooks.json, next to any bundles that are already there.

4. In each command, replace ${CLAUDE_PLUGIN_ROOT} with the plugin folder. Use forward slashes:

   ```json %USERPROFILE%.gemini\config\hooks.json theme={"dark"}
   {
     "agentmemory": {
       "enabled": true,
       "PreInvocation": [
         { "type": "command", "command": "node C:/agentmemory/plugin/scripts/antigravity-bridge.mjs PreInvocation", "timeout": 10 }
       ]
     }
   }
   ```

## Manual setup: Antigravity (cont. 1)

   Copy all four events from the manifest (PreInvocation, PreToolUse, PostToolUse, Stop), not only this one. Keep the matcher wrappers on the two tool events as they are in the manifest. See [Antigravity](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-antigravity.md) for the full file.

5. Restart Antigravity.

After you upgrade agentmemory, copy the plugin folder again.

## After an upgrade

Hook paths include the installed package folder. After you upgrade agentmemory, run agentmemory connect <agent> --with-hooks again, or update the paths by hand.

## Check the setup

1. Run agentmemory doctor. See [Doctor checks](by-subject/agentmemory-site/docs/agentmemory-site-docs-doctor.md).
2. Run one prompt in the agent.
3. Open http://localhost:3113. The Sessions tab shows the session when the hooks run.

If MCP tools work but the Sessions tab stays empty, the hooks do not run. See [MCP only or hooks](by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-capture-modes.md).
