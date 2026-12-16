---
title: "Antigravity"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/integrations/antigravity.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Antigravity."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-antigravity-2.md
---

# Antigravity

> Source: https://www.agent-memory.dev/docs/integrations/antigravity.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Antigravity.

> One shared MCP and hooks config for Antigravity IDE 2.0 and the agy CLI

Antigravity IDE 2.0 and the agy CLI now share one customization directory, ~/.gemini/config/. agentmemory still ships one adapter per surface, antigravity for the IDE and antigravity-cli for agy, but both write the same mcp_config.json and the same hooks.json, so wiring either command wires both.

## Antigravity (continued 1)

> [tab] Antigravity IDE
>
> ```bash theme={"dark"}
> npx @agentmemory/agentmemory connect antigravity --with-hooks
> ```
>
> 1. Start agentmemory
>
> ```bash theme={"dark"}
> npx @agentmemory/agentmemory
> ```
>
> 2. Run connect
>
> The adapter writes the shared ~/.gemini/config/mcp_config.json. --with-hooks also merges capture hooks into the shared ~/.gemini/config/hooks.json, the same file the agy tab writes.
>
> 3. Restart Antigravity
>
> Restart the IDE so the MCP server and hooks load.
>
> 4. Verify
>
> Ask the agent to save a fact with memory_save, then search it:
>
> ```bash theme={"dark"}
> curl -X POST http://localhost:3111/agentmemory/smart-search \
>   -H "Authorization: Bearer $(cat ~/.agentmemory/secret)" \
>   -H 'Content-Type: application/json' \
>   -d '{"query": "the fact you saved"}'
> ```
>
> The written entry:
>
> ```json ~/.gemini/config/mcp_config.json theme={"dark"}
> {
>   "mcpServers": {
>     "agentmemory": {
>       "command": "npx",
>       "args": ["-y", "@agentmemory/mcp"],
>       "env": {}
>     }
>   }
> }
> ```
>
> > [!NOTE]
> >
> > Antigravity does not expand shell-style ${VAR:-default} placeholders, so the entry carries no env values. The MCP shim subprocess inherits the host process's own environment instead, and resolves AGENTMEMORY_URL and the generated secret at ~/.agentmemory/secret itself for this loopback URL, the same way the CLI does. Set AGENTMEMORY_URL or AGENTMEMORY_SECRET in the shell that launches Antigravity to override either one; see [security](by-subject/agentmemory-site/docs/agentmemory-site-docs-security.md).
>
> connect also upserts the memory-usage guideline into ~/.gemini/GEMINI.md (Antigravity does not read AGENTS.md). Skip with --no-guidelines.

## Antigravity (continued 2)

> [tab] Antigravity CLI (agy)
>
> ```bash theme={"dark"}
> npx @agentmemory/agentmemory connect antigravity-cli --with-hooks
> ```
>
> Detection keys off ~/.gemini/antigravity-cli/, which only the CLI creates; ~/.gemini/ alone would also match Gemini CLI. MCP lands in the same ~/.gemini/config/mcp_config.json as the IDE tab, with the same empty env block, and /mcp inside agy lists configured servers.
>
> --with-hooks merges the bundled manifest into ~/.gemini/config/hooks.json. Antigravity's hooks file is not the Claude Code envelope; it is a map of named bundles, and the two event shapes inside are load-bearing. Tool events take a { matcher, hooks } wrapper; lifecycle events take a flat handler list:
>
> ```json ~/.gemini/config/hooks.json theme={"dark"}
> {
>   "agentmemory": {
>     "enabled": true,
>     "PreInvocation": [
>       { "type": "command", "command": "node <plugin>/scripts/antigravity-bridge.mjs PreInvocation", "timeout": 10 }
>     ],
>     "PreToolUse": [
>       {
>         "matcher": "view_file|view_code_item|read_file|edit_file|replace_file_content|write_to_file|create_file|grep_search|codebase_search|find_by_name|list_dir",
>         "hooks": [
>           { "type": "command", "command": "node <plugin>/scripts/antigravity-bridge.mjs PreToolUse", "timeout": 10 }
>         ]
>       }
>     ],
>     "PostToolUse": [
>       {
>         "matcher": "",
>         "hooks": [
>           { "type": "command", "command": "node <plugin>/scripts/antigravity-bridge.mjs PostToolUse", "timeout": 10 }
>         ]
>       }
>     ],
>     "Stop": [
>       { "type": "command", "command": "node <plugin>/scripts/antigravity-bridge.mjs Stop", "timeout": 10 }
>     ]
>   }
> }
> ```
>
> <plugin> is resolved at install time to the absolute path of the bundled plugin/ directory; agy expands no env vars. The merge owns exactly the top-level bundles whose commands point under the bundled scripts/ directory, so your own named bundles survive re-installs.
>
