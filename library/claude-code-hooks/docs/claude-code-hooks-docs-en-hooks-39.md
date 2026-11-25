---
title: "Hooks reference: PreSkillShellCommand (cont. 1)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: PreSkillShellCommand (cont. 1)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-38.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-40.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: PreSkillShellCommand (cont. 1).

## PreSkillShellCommand (cont. 1)

* Matcher: use Bash|PowerShell to cover [both tools that run injected commands](https://code.claude.com/docs/en/skills.md#how-injected-commands-run).
* Type: use a command, http, or mcp_tool hook that isn't async, because an async hook can't block. If you configure a prompt or agent hook on this event, Claude Code can't run it and blocks each command the hook matches.
* Location: define the hook in a settings file, such as managed settings, or in a plugin. A skill's injected commands run without the hooks in its own frontmatter on its first load in a session and on loads inside a subagent. A [forked skill](https://code.claude.com/docs/en/skills.md#run-skills-in-a-subagent)'s injected commands run without the hooks in its own frontmatter or in its subagent's definition.
* Failures: set onFailure: "block" so the command doesn't run when the hook fails or times out.

You can reuse the blocking script from How a hook resolves.

On macOS and Linux, this entry in .claude/settings.json runs the script in exec form:

```json theme={null}
{
  "hooks": {
    "PreSkillShellCommand": [
      {
        "matcher": "Bash|PowerShell",
        "hooks": [
          { "type": "command", "command": "${CLAUDE_PROJECT_DIR}/.claude/hooks/block-rm.sh", "args": [], "onFailure": "block" }
        ]
      }
    ]
  }
}
```

On Windows, replace command and args in this entry with the ones in the Windows tab of How a hook resolves.

To test this example on macOS or Linux, create .claude/skills/hook-test/SKILL.md with the single line  !echo 'rm -rf' . This [read-only command](https://code.claude.com/docs/en/permissions.md#read-only-commands) needs no approval and deletes nothing. Start a session in your terminal and type /hook-test. You see Not run in /hook-test: echo 'rm -rf' (blocked by hook: Destructive command blocked by hook).

## PreSkillShellCommand (cont. 2)

#### Commands that reach a PreSkillShellCommand hook

Your script runs after the [permission check on injected commands](https://code.claude.com/docs/en/skills.md#permission-checks-on-injected-commands), so it gets the commands that passed. It also runs in bypassPermissions mode.

In auto mode, a command that would otherwise need approval doesn't run while the skill loads. Claude can run it afterward as a tool call, which fires PreToolUse and not this event, so keep your script on both events.

#### PreSkillShellCommand input

In addition to the common input fields, which include permission_mode, PreSkillShellCommand hooks receive the fields in this table:

| Field | Description |
| :- | :- |
| tool_name | The tool that runs the command, Bash or PowerShell |
| tool_input.command | The shell command as it would run |
| tool_use_id | ID of this command, which names no tool call in the transcript |
| command_name | Name of the skill or command that is loading, such as pr-summary, or my-plugin:deploy for a plugin's skill |
| command_source | Where the skill or command comes from, such as userSettings, projectSettings, policySettings, plugin, or builtin |
| invoked_by | "user" when you typed the skill's name or an Agent SDK app sent it, or "claude" when Claude or a [session-scoped scheduled task](https://code.claude.com/docs/en/scheduled-tasks.md) invoked the skill. "other" for anything else, such as a subagent that [preloads the skill](https://code.claude.com/docs/en/sub-agents.md#preload-skills-into-subagents). |

#### PreSkillShellCommand decision control

To block an injected command, have your script exit 2 or return permissionDecision: "deny", and the skill loads without running that command. You can block a command from this hook, but you can't approve or change one.
