---
title: "Hooks reference: PermissionRequest (cont. 3)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: PermissionRequest (cont. 3)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-51.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-53.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: PermissionRequest (cont. 3).

## PermissionRequest (cont. 3)

| type | Fields | Effect |
| :- | :- | :- |
| addRules | rules, behavior, destination | Adds permission rules. rules is an array of {toolName, ruleContent?} objects. Omit ruleContent to match the whole tool. behavior is "allow", "deny", or "ask" |
| replaceRules | rules, behavior, destination | Replaces all rules of the given behavior at the destination with the provided rules |
| removeRules | rules, behavior, destination | Removes matching rules of the given behavior |
| setMode | mode, destination | Changes the permission mode. Valid modes are default, auto, acceptEdits, dontAsk, bypassPermissions, plan, and manual as an alias for default |
| addDirectories | directories, destination | Adds working directories. directories is an array of path strings |
| removeDirectories | directories, destination | Removes working directories |

In rules, for a [permission rule](https://code.claude.com/docs/en/permissions.md#permission-rule-syntax) written Tool(specifier), toolName is the tool's name and ruleContent is the specifier:

* Bash(npm test): { "toolName": "Bash", "ruleContent": "npm test" }
* Bash or Bash(*): { "toolName": "Bash" }, because both match the whole tool
* mcp__github__get_issue: { "toolName": "mcp__github__get_issue" }

Leave ruleContent out of an allow rule for an [MCP tool](https://code.claude.com/docs/en/permissions.md#mcp). If you add it, the rule doesn't match any call.

## PermissionRequest (cont. 4)

> [!NOTE]
>
> setMode with bypassPermissions only takes effect if you launched the session with bypass mode already available: --dangerously-skip-permissions, --permission-mode bypassPermissions, --allow-dangerously-skip-permissions, or permissions.defaultMode: "bypassPermissions" in [user, --settings, or managed settings](https://code.claude.com/docs/en/settings-reference#permissions-defaultmode). Otherwise the update is a no-op. The update is also a no-op when [permissions.disableBypassPermissionsMode](https://code.claude.com/docs/en/permissions#managed-settings) disables the mode, or when the session starts in [restricted mode](https://code.claude.com/docs/en/cli-reference.md#cli-flags).
>
> bypassPermissions is never persisted as defaultMode regardless of destination.

The destination field on every entry determines whether the change stays in memory or persists to a settings file.

| destination | Writes to |
| :- | :- |
| session | in-memory only, discarded when the session ends |
| localSettings | .claude/settings.local.json |
| projectSettings | .claude/settings.json |
| userSettings | ~/.claude/settings.json |

A hook can echo one of the permission_suggestions it received as its own updatedPermissions output.
