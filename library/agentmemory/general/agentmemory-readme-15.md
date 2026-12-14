---
title: "agentmemory README: Other agents (cont. 4)"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use agentmemory README: Other agents (cont. 4)."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-14.md
  - by-subject/agentmemory/general/agentmemory-readme-16.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use agentmemory README: Other agents (cont. 4).

## Other agents (cont. 4)

| Agent | Config file | Notes |
|---|---|---|
| Codex CLI (full plugin) | Codex plugin marketplace | codex plugin marketplace add rohitg00/agentmemory then codex plugin add agentmemory@agentmemory. Registers MCP + 6 lifecycle hooks + 18 skills. Trust hooks and verify capture in your host; see [Codex setup and validation](by-subject/agentmemory/docs/agentmemory-docs-plugins-codex-local.md). |
| OpenCode (MCP only) | opencode.json | Different shape: top-level mcp key, command as array: {"mcp": {"agentmemory": {"type": "local", "command": ["npx", "-y", "@agentmemory/mcp"], "enabled": true}}}. |
| OpenCode (full plugin) | plugin/opencode/ | 22 auto-capture hooks covering session lifecycle, messages, tools, errors. Project attribution is per-session, so one OpenCode process spanning several repositories files each session under its own project. Two slash commands (/recall, /remember). Copy plugin/opencode/ into your OpenCode workspace and add the plugin entry to opencode.json. See [plugin/opencode/README.md](https://github.com/rohitg00/agentmemory/blob/v0.9.36/plugin/opencode/README.md) for the full hook table + gap analysis. |
| pi | Active Pi agent directory, default ~/.pi/agent | agentmemory connect pi --with-mcp installs native recall/capture, offline replay, 18 skills and the full MCP toolset. Or build integrations/pi and use pi install ./integrations/pi; after npm publication, pi install npm:@agentmemory/pi. Use one method and run /reload. See [setup and migration](https://github.com/rohitg00/agentmemory/blob/v0.9.36/integrations/pi/). |
| Oh My Pi (OMP) | Active OMP agent directory, default ~/.omp/agent/config.yml | agentmemory connect omp --with-mcp installs native recall/capture, offline replay, 18 skills and the full MCP toolset. Restart OMP and run /agentmemory-status. See [setup, profiles and commands](https://github.com/rohitg00/agentmemory/blob/v0.9.36/integrations/omp/). |

## Other agents (cont. 5)

| Agent | Config file | Notes |
|---|---|---|
| Hermes Agent | $HERMES_HOME/config.yaml, default ~/.hermes/config.yaml | hermes plugins install agentmemory installs the [Hermes catalog entry](https://hermes-agent.nousresearch.com/marketplace/agentmemory) at its reviewed commit. agentmemory connect hermes installs the native provider and skills. Configure its scoped credentials with hermes memory setup. Add --with-mcp for the wider tool surface. See [setup and scope](https://github.com/rohitg00/agentmemory/blob/v0.9.36/integrations/hermes/). |
| Qwen Code | ~/.qwen/settings.json | agentmemory connect qwen writes the standard mcpServers block. Configure the host’s hooks separately for automatic capture. |
| Antigravity IDE / 2.0 | ~/.gemini/config/mcp_config.json | agentmemory connect antigravity --with-hooks installs MCP and capture hooks in the shared customization directory. See [Antigravity setup and limits](by-subject/agentmemory/docs/agentmemory-docs-plugins-antigravity.md). |
| Antigravity CLI (agy) | ~/.gemini/config/mcp_config.json | agentmemory connect antigravity-cli --with-hooks uses the same MCP and hook configuration as current IDE versions. Existing installations should refresh with --force; see the [upgrade notes](by-subject/agentmemory/docs/agentmemory-docs-plugins-antigravity.md). |
| Kiro | ~/.kiro/settings/mcp.json | agentmemory connect kiro writes the user-level config. Workspace overrides go in .kiro/settings/mcp.json next to your code. |
| Warp | ~/.warp/.mcp.json | agentmemory connect warp writes the standard mcpServers block. Use npx skills add rohitg00/agentmemory -a warp for skills. |
| Cline (CLI) | ~/.cline/data/settings/cline_mcp_settings.json | agentmemory connect cline writes the standard mcpServers block. Set CLINE_MCP_SETTINGS_PATH to use another settings file. VS Code extension users: paste the same block via Cline Settings → MCP Servers → Edit JSON. |
