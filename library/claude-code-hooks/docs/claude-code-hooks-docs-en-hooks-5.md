---
title: "Hooks reference: Hook locations"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: Hook locations."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-4.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-6.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: Hook locations.

## Hook locations

Where you define a hook determines its scope:

| Location | Scope | Shareable |
| :- | :- | :- |
| ~/.claude/settings.json | All your projects | No, local to your machine |
| .claude/settings.json | Single project | Yes, can be committed to the repo |
| .claude/settings.local.json | Single project | No, gitignored when Claude Code saves a setting to it |
| Managed policy settings | Organization-wide | Yes, admin-controlled |
| [Plugin](https://code.claude.com/docs/en/plugins/overview.md) hooks/hooks.json | When plugin is enabled | Yes, bundled with the plugin |
| [Skill](https://code.claude.com/docs/en/skills.md) frontmatter | See Hooks in skills and agents | Yes, defined in the skill file |
| [Subagent](https://code.claude.com/docs/en/sub-agents.md) frontmatter | While that subagent is running | Yes, defined in the subagent file |

[Cloud sessions](https://code.claude.com/docs/en/claude-code-on-the-web.md) don't read your local ~/.claude/settings.json. In a [self-hosted environment](https://code.claude.com/docs/en/self-hosted-environments-configuration.md#permissions-and-tool-approval), Claude Code also runs the hooks the operator seeded from the runner host's ~/.claude/, and it runs the hooks in the runner image's managed settings file when that file is among the [managed sources Claude Code applies](https://code.claude.com/docs/en/managed-settings.md#how-claude-code-combines-managed-sources), which by default means only when neither server-managed settings nor an MDM-delivered Claude Code policy supplies the managed tier. See [what carries over from your setup](https://code.claude.com/docs/en/cloud-environments.md#what-carries-over-from-your-setup) for which settings files and plugins, and so which hooks, reach a cloud session.

For details on settings file resolution, see [settings](https://code.claude.com/docs/en/settings.md).

## Hook locations (cont. 1)

Hooks from settings files, managed policy settings, and plugins also run inside [subagents](https://code.claude.com/docs/en/sub-agents.md). When a subagent calls a tool, tool events such as PreToolUse and PostToolUse fire the same configured hooks as in the main conversation, and the input carries the agent_id and agent_type common input fields that identify the subagent.

Administrators can use [allowManagedHooksOnly](https://code.claude.com/docs/en/settings-reference#allowmanagedhooksonly) in [managed settings](https://code.claude.com/docs/en/managed-settings.md) to restrict which hooks run:

* Your user, project, local, and plugin hooks are blocked. Hooks from plugins force-enabled in managed settings enabledPlugins are exempt
* Claude Code also narrows your [statusLine](https://code.claude.com/docs/en/statusline) and [fileSuggestion](https://code.claude.com/docs/en/settings-reference#filesuggestion) settings to managed settings
* Claude Code also disables plugins with a [command source](https://code.claude.com/docs/en/plugins/marketplace-reference#command-plugin-source), including plugins force-enabled in managed settings enabledPlugins, unless [disableCommandPluginSources](https://code.claude.com/docs/en/settings-reference#disablecommandpluginsources) is explicitly set to false. command sources require Claude Code v2.1.229 or later
* Claude Code also blocks marketplace [headersHelper commands](https://code.claude.com/docs/en/plugins/host-marketplace#authenticate-archive-downloads) unless [disableCommandPluginSources](https://code.claude.com/docs/en/settings-reference#disablecommandpluginsources) is explicitly set to false, except for a marketplace that managed settings themselves declare

See [what runs under allowManagedHooksOnly](https://code.claude.com/docs/en/settings-reference#what-runs-under-allowmanagedhooksonly).
