---
title: "agentmemory README: Upgrade / Maintenance"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use agentmemory README: Upgrade / Maintenance."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-9.md
  - by-subject/agentmemory/general/agentmemory-readme-11.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use agentmemory README: Upgrade / Maintenance.

## Upgrade / Maintenance

Use the maintenance command when you intentionally want to update your local runtime:

```bash
npx -y @agentmemory/agentmemory@latest upgrade
```

The command offers to reinstall the engine. It refreshes JavaScript dependencies only when the current package.json identifies AgentMemory, depends on @agentmemory/agentmemory, or declares both iii-sdk and @iii-dev/helpers. To replace a global CLI, follow the [upgrade guide](by-subject/agentmemory/docs/agentmemory-docs-upgrades-iii-0-25.md). Back up your data first.

## Claude Code (one block, paste it)

```text
Install agentmemory: run `npx -y @agentmemory/agentmemory@latest` in a separate terminal to start the memory server. Then run `/plugin marketplace add rohitg00/agentmemory` and `/plugin install agentmemory`. The plugin registers 12 hooks, 18 skills and its bundled stdio MCP bridge through `.mcp.json`. It lists the running daemon's enabled tools. Verify the daemon with `curl -fsS http://localhost:3111/agentmemory/livez`. The real-time viewer is at http://localhost:3113. Set `EMBEDDING_PROVIDER=local` in `~/.agentmemory/.env` and restart to opt into on-device semantic recall.
```

#### Claude Code without the plugin install (MCP-standalone path)

If you wire agentmemory's MCP server directly through the default ~/.claude.json file instead of using /plugin install, Claude Code never resolves ${CLAUDE_PLUGIN_ROOT} and you have to point hook scripts at absolute paths in the default ~/.claude/settings.json file. Those paths can include a package version, so an upgrade can leave hooks pointing at a missing directory.

Workaround:

```bash
agentmemory connect claude-code --with-hooks
```

## Claude Code (one block, paste it) (cont. 1)

This command configures the MCP server and merges the bundled hooks into Claude Code’s user configuration. When CLAUDE_CONFIG_DIR is unset, empty, or whitespace-only, it uses ~/.claude.json for MCP and ~/.claude/settings.json for hooks. Other directory values are used exactly as provided, including leading and trailing whitespace. For a custom directory, set CLAUDE_CONFIG_DIR to the same non-empty value for this command and Claude Code; the files are then $CLAUDE_CONFIG_DIR/.claude.json and $CLAUDE_CONFIG_DIR/settings.json, respectively. Claude Code must receive this value in its launch environment, even if the connector reads it from AgentMemory’s .env. Create the custom directory before running this command; otherwise, the connector skips Claude Code as not detected. If the shell value is whitespace-only, unset CLAUDE_CONFIG_DIR before launching Claude Code so it also uses the default profile. Use an absolute path. Relative paths are resolved from the working directory, so both commands must run from the same directory.

Hook commands use absolute paths to the installed package’s bundled plugin/ directory. Re-run the command after upgrading agentmemory to refresh those paths. User entries in the configuration files are preserved; only previous agentmemory entries are replaced. Using /plugin install remains the recommended approach.

For a remote server with the plugin, enter its https:// URL and secret in the plugin settings that Claude Code asks for when you enable the plugin. The hooks and the bundled MCP server read both from there. With the URL setting empty, they use AGENTMEMORY_URL from your environment, then http://localhost:3111; with the secret setting empty, they send only the local server's own secret, and only to a loopback address. With agentmemory connect claude-code there are no plugin settings: set AGENTMEMORY_URL and AGENTMEMORY_SECRET in the environment that starts Claude Code.
