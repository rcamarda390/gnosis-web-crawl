---
title: "Hooks reference: ConfigChange (cont. 1)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: ConfigChange (cont. 1)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-67.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-69.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: ConfigChange (cont. 1).

## ConfigChange (cont. 1)

In addition to the common input fields, ConfigChange hooks receive source and optionally file_path. The source field indicates which configuration type changed, and file_path provides the path to the specific file that was modified.

```json theme={null}
{
  "session_id": "abc123",
  "transcript_path": "/Users/.../.claude/projects/.../00893aaf-19fa-41d2-8238-13269b9b3ca0.jsonl",
  "cwd": "/Users/...",
  "hook_event_name": "ConfigChange",
  "source": "project_settings",
  "file_path": "/Users/.../my-project/.claude/settings.json"
}
```

#### ConfigChange decision control

ConfigChange hooks can block configuration changes from taking effect. Use exit code 2 or a JSON decision to prevent the change. When blocked, the new settings are not applied to the running session.

| Field | Description |
| :- | :- |
| decision | "block" prevents the configuration change from being applied. Omit to allow the change |
| reason | Accepted but never shown |

```json theme={null}
{
  "decision": "block",
  "reason": "Configuration changes to project settings require admin approval"
}
```

policy_settings changes can't be blocked. Hooks still fire for policy_settings sources when a managed settings file on the machine changes, so you can use them to log those edits, but any blocking decision is ignored. This ensures enterprise-managed settings always take effect. Claude Code doesn't run ConfigChange hooks when [server-managed settings](https://code.claude.com/docs/en/server-managed-settings.md) arrive or refresh.

Claude Code acts on the blocking decision from a ConfigChange hook's JSON output and discards systemMessage and continue. A blocked change surfaces no message to you or to Claude, whether you block with reason or with stderr on exit 2. Claude Code only writes a line to the debug log.

## CwdChanged

Runs when a shell command in the main conversation changes the working directory, for example when Claude executes a cd command. Use this to react to directory changes: reload environment variables, activate project-specific toolchains, or run setup scripts automatically. Pairs with FileChanged for tools like [direnv](https://direnv.net/) that manage per-directory environment.

CwdChanged hooks have access to CLAUDE_ENV_FILE. If your hook writes variables to that file, they persist into subsequent Bash commands until the next CwdChanged event, when Claude Code clears them.

CwdChanged doesn't support matchers and fires on every occurrence.

#### CwdChanged input

In addition to the common input fields, CwdChanged hooks receive old_cwd and new_cwd.

```json theme={null}
{
  "session_id": "abc123",
  "transcript_path": "/Users/.../.claude/projects/.../transcript.jsonl",
  "cwd": "/Users/my-project/src",
  "hook_event_name": "CwdChanged",
  "old_cwd": "/Users/my-project",
  "new_cwd": "/Users/my-project/src"
}
```

#### CwdChanged output

In addition to the JSON output fields available to all hooks, CwdChanged hooks can return watchPaths to dynamically set which file paths FileChanged watches:

| Field | Description |
| :- | :- |
| watchPaths | Array of absolute paths. Replaces the current dynamic watch list. Paths from your matcher configuration are always watched. Returning an empty array clears the dynamic list, which is typical when entering a new directory |

CwdChanged hooks have no decision control. They can't block the directory change.

Claude Code reads watchPaths and systemMessage from their JSON output and discards continue. In interactive sessions, it shows the systemMessage as a brief terminal notification. The message doesn't reach the SDK message stream.
