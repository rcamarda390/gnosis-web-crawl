---
title: "Hooks reference: TeammateIdle"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: TeammateIdle."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-66.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-68.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: TeammateIdle.

## TeammateIdle

Runs when an [agent team](https://code.claude.com/docs/en/agent-teams.md) teammate is about to go idle after finishing its turn. Use this to enforce quality gates before a teammate stops working, such as requiring passing lint checks or verifying that output files exist.

TeammateIdle hooks don't support matchers and fire on every occurrence.

#### TeammateIdle input

In addition to the common input fields, TeammateIdle hooks receive teammate_name and team_name.

```json theme={null}
{
  "session_id": "abc123",
  "transcript_path": "/Users/.../.claude/projects/.../00893aaf-19fa-41d2-8238-13269b9b3ca0.jsonl",
  "cwd": "/Users/...",
  "permission_mode": "default",
  "hook_event_name": "TeammateIdle",
  "teammate_name": "researcher",
  "team_name": "session-a1b2c3d4"
}
```

| Field | Description |
| :- | :- |
| teammate_name | Name of the teammate that is about to go idle |
| team_name | Deprecated. Session-derived team name; will be removed in a future release |
| agent_id | On this event, the common input field identifies the [in-process teammate](https://code.claude.com/docs/en/agent-teams.md#choose-a-display-mode) that is about to go idle. May be absent. Requires Claude Code v2.1.290 or later |

#### TeammateIdle decision control

With a TeammateIdle hook, you can keep the teammate working or let it go idle:

* Exit code 2: the teammate receives the stderr message as feedback and continues working.
* JSON {"decision": "block", "reason": "..."}: the teammate receives reason and continues working.
* JSON {"continue": false, "stopReason": "..."}: the teammate [goes idle](https://code.claude.com/docs/en/agent-teams.md#start-your-first-agent-team) even if another of your TeammateIdle hooks blocks. The stopReason appears in the teammate's transcript.

This example checks that a build artifact exists before allowing a teammate to go idle:

## TeammateIdle (cont. 1)

```bash theme={null}
#!/bin/bash

if [ ! -f "./dist/output.js" ]; then
  echo "Build artifact missing. Run the build before stopping." >&2
  exit 2
fi

exit 0
```

## ConfigChange

Runs when a configuration file changes during a session. Use this to audit settings changes, enforce security policies, or block unauthorized modifications to configuration files.

Claude Code runs ConfigChange hooks when a settings file, a managed policy file, or a skill file changes. For managed policy, it runs them only when managed-settings.json or a file in managed-settings.d/ changes.

The matcher filters on the configuration source:

| Matcher | When it fires |
| :- | :- |
| user_settings | ~/.claude/settings.json changes |
| project_settings | .claude/settings.json changes |
| local_settings | .claude/settings.local.json changes |
| policy_settings | managed-settings.json or a file in managed-settings.d/ changes |
| skills | A skill file in .claude/skills/ changes |

Changes such as these take effect without running the hooks:

* Rules and settings you save with Yes, and don't ask again, /permissions, or /model, in the session you saved them from. If another open session loads the same file, the hooks run there.
* Updates to [server-managed settings](https://code.claude.com/docs/en/server-managed-settings.md), macOS managed preferences, or Windows registry policy
* On WSL with [wslInheritsWindowsSettings](https://code.claude.com/docs/en/settings-reference#wslinheritswindowssettings), a changed Windows-side managed settings file, which Claude Code picks up on its policy poll

This example logs configuration changes for security auditing:

```json theme={null}
{
  "hooks": {
    "ConfigChange": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "${CLAUDE_PROJECT_DIR}/.claude/hooks/audit-config-change.sh",
            "args": []
          }
        ]
      }
    ]
  }
}
```

#### ConfigChange input
