---
title: "Migrate customizations to the Copilot harness in VS Code: Find every hook source (cont. 2)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Migrate customizations to the Copilot harness in VS Code: Find every hook source (cont. 2)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations-9.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations-11.md
---

# Migrate customizations to the Copilot harness in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migrate customizations to the Copilot harness in VS Code: Find every hook source (cont. 2).

## Find every hook source (cont. 2)

| Source | What to review for the Copilot harness |
|--------|---------------------------------------|
| Administrator-managed hooks | Coordinate changes with the administrator. Policy hooks and managed plugin hooks have different discovery and trust rules from personal files. See [enterprise hook controls](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md). |

The Copilot harness combines applicable hooks from multiple sources; adding a repository copy does not replace a user or plugin copy. Avoid running both the original and migrated hook. For a shared setup used across repositories, consider distributing the converted hooks and scripts in a plugin rather than copying them into each repository.

Plugin-wide hooks and hooks in a plugin-provided agent's frontmatter are separate configurations. Keep an agent's scoped hooks in its frontmatter when packaging it. Moving them to plugin-wide or repository-wide execution broadens which agents trigger them and is not an equivalent migration.

## Compare configuration and script contracts

The following table compares the [Local implementation](https://github.com/microsoft/vscode/blob/1.142.0/src/vs/workbench/contrib/chat/common/promptSyntax/hookSchema.ts) with the documented [Copilot command-hook contract](https://docs.github.com/en/copilot/reference/hooks-reference#command-hooks). Compatibility aliases do not make the two execution environments identical.

## Compare configuration and script contracts (cont. 1)

| Area | Existing Local hook | Copilot migration action |
|------|---------------------|--------------------------|
| File format | A hooks event map, commonly with PascalCase names. Local also accepts Copilot event and command aliases. | Use the documented standalone JSON format with version: 1, or an inline hooks map in a supported settings file. |
| Command selection | command, with windows, linux, and osx overrides. Local also accepts bash and powershell. | Standalone command hooks document command as a fallback and bash or powershell as platform commands. Preserve separate Linux and macOS behavior in a script if needed. Agent-scoped hooks also document windows, linux, and osx; do not assume identical field support for every source. |
| Arguments | Event data arrives on stdin, not as positional command arguments. | Continue reading JSON from stdin. exec with args is a separate, shell-free invocation option, not an event-payload mapping. Do not combine it with shell command fields. |
| Working directory | Relative cwd resolves from the workspace root; Local also resolves absolute paths and ~. | Copilot supports repository-relative or absolute cwd. Recheck paths when moving a user hook, plugin, or workspace to a remote host or worktree. |
| Environment | env adds values to the extension host's inherited environment. | Review the destination's inherited variables and documented expansion rules. Neither env nor cwd grants additional sandbox access. |
| Timeout | Default 30 seconds. Local prefers timeout over timeoutSec if both are present. | Default 30 seconds. Copilot prefers timeoutSec over its timeout alias. Specify only one field. |
| Common input | ISO timestamp, session_id, hook_event_name, and optional transcript information. | camelCase events use sessionId and a numeric epoch-millisecond timestamp. PascalCase aliases select compatible snake_case fields and ISO timestamps. |
