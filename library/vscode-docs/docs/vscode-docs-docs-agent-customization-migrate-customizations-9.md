---
title: "Migrate customizations to the Copilot harness in VS Code: Prepare hooks for migration"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Migrate customizations to the Copilot harness in VS Code: Prepare hooks for migration."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations-8.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations-10.md
---

# Migrate customizations to the Copilot harness in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migrate customizations to the Copilot harness in VS Code: Prepare hooks for migration.

## Prepare hooks for migration

Before editing a configuration or starting a Copilot session:

1. Back up the original configuration and its scripts, including user settings that are not in source control.
1. Record which hooks are enabled, disabled, or excluded by Local discovery settings. In Copilot sessions, setting(chat.useHooks) uses User settings or policy to control repository and custom-agent hooks, but does not stop user hooks, policy hooks, or hooks loaded directly from plugin folders. chat.useClaudeHooks and chat.hookFilesLocations do not configure Copilot discovery. A previously ignored file can become active without being moved. Review [hook execution controls](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md).
1. Keep unvalidated configurations outside discovered sources. For example, stage a standalone file with a .json.disabled suffix, and use a new script filename rather than overwriting the original. For inline settings, prepare the new hooks entries separately before merging them.
1. Preserve intentionally disabled hooks using the destination's controls. Do not activate the original and converted configurations together.

For standalone Copilot hook files, top-level disableAllHooks: true skips only the hooks in that file. In repository Copilot settings, the same property skips hooks from all non-policy sources for that repository. Policy hooks are not disabled by this control. See [disabling hooks](https://docs.github.com/en/copilot/reference/hooks-reference#disable-all-hooks), and coordinate managed-hook changes with your administrator.

## Find every hook source

Inventory each configuration and the scripts it invokes before changing anything. Preserve personal hooks at user scope and shared hooks with their repository or plugin.

## Find every hook source (cont. 1)

| Source | What to review for the Copilot harness |
|--------|---------------------------------------|
| Repository hook files | Use .github/hooks/*.json at the repository root. Review the script paths as well as the JSON. |
| User hook files | Use *.json files under ~/.copilot/hooks/, or %USERPROFILE%\.copilot\hooks\ on Windows. Copilot uses $COPILOT_HOME/hooks/ when COPILOT_HOME is set. Check the destination process's home directory. |
| Additional Local locations | chat.hookFilesLocations does not configure Copilot discovery. Move the configuration and its dependencies to a supported source, or package shared hooks in a plugin. |
| Repository settings | The Copilot harness reads an inline hooks map from .github/copilot/settings.json and .github/copilot/settings.local.json. It also reads repository .claude/settings.json and .claude/settings.local.json. Preserve other settings; do not replace a settings file with a standalone hook-file envelope. |
| User settings | Copilot reads inline hooks from ~/.copilot/settings.json, not ~/.copilot/config.json. Do not assume a Local hook in ~/.claude/settings.json is discovered by Copilot. Move it to a documented Copilot user source. |
| Custom agent frontmatter | Preserve the agent's hooks map and review the [agent-scoped hook contract](https://docs.github.com/en/copilot/reference/hooks-reference#agent-scoped-hooks). VS Code forwards scoped hooks for converted agents, including plugin-provided agents. Verify execution and expected decisions before completing the migration. Copilot excludes scoped hooks from remote or organization-hosted agent definitions. |
| Installed plugins | Update the plugin's source package or obtain an updated version from its publisher. Do not patch an installation cache. Keep scripts with the plugin and review its path variables, events, and payloads. See [hooks in plugins](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference.md). |
