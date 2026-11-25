---
title: "Automate actions with hooks: Configure hook location"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks-guide.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Automate actions with hooks: Configure hook location."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide-13.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide-15.md
---

# Automate actions with hooks

> Source: https://code.claude.com/docs/en/hooks-guide.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Automate actions with hooks: Configure hook location.

## Configure hook location

Where you add a hook determines its scope:

| Location | Scope | Shareable |
| :- | :- | :- |
| ~/.claude/settings.json | All your projects | No, local to your machine |
| .claude/settings.json | Single project | Yes, can be committed to the repo |
| .claude/settings.local.json | Single project | No, gitignored when Claude Code saves a setting to it |
| Managed policy settings | Organization-wide | Yes, admin-controlled |
| [Plugin](https://code.claude.com/docs/en/plugins/overview.md) hooks/hooks.json | When plugin is enabled | Yes, bundled with the plugin |
| [Skill](https://code.claude.com/docs/en/skills.md) frontmatter | See [Hooks in skills and agents](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) | Yes, defined in the skill file |
| [Subagent](https://code.claude.com/docs/en/sub-agents.md) frontmatter | While that subagent is running | Yes, defined in the subagent file |

Run [/hooks](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) in Claude Code to browse all configured hooks grouped by event.

To disable hooks, set "disableAllHooks": true in your settings file. Claude Code reads the value left after [settings precedence](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) applies, so a project's settings file can override yours. Hooks configured in managed settings still run unless disableAllHooks is also set there. For the full reach of each level, see [disableAllHooks](https://code.claude.com/docs/en/settings-reference#disableallhooks).

If you edit settings files directly while Claude Code is running, the file watcher normally picks up hook changes automatically.

## Prompt-based hooks

For decisions that require judgment rather than deterministic rules, use type: "prompt" hooks. Instead of running a shell command, Claude Code sends your prompt and the hook's input data to a Claude model to make the decision. You can specify a different model with the model field if you need more capability.

The model's only job is to return its decision as JSON:

* "ok": true: the action proceeds
* "ok": false: what happens depends on the event:
  * Stop and SubagentStop: the reason is fed back to Claude so it keeps working, unless the response also sets "impossible": true to mark the condition as one that can never be satisfied, in which case Claude Code allows the stop and the turn ends
  * PreToolUse: the tool call is denied; by default the turn ends and the deny reason appears in the chat as a warning line. Set continueOnBlock: true on the hook to instead return the reason to Claude as the tool error, so it can adjust and continue
  * PostToolUse: by default the turn ends and the reason appears in the chat as a warning line. Set continueOnBlock: true to feed the reason back to Claude and continue the turn instead
  * PostToolBatch, UserPromptSubmit, and UserPromptExpansion: the turn ends and the reason appears in the chat as a warning line

This example uses a Stop hook to ask the model whether all requested tasks are complete. If the model returns "ok": false because the condition isn't met yet, Claude keeps working and uses the reason as its next instruction:

```json theme={null}
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "prompt",
            "prompt": "Check if all tasks are complete. If not, respond with {\"ok\": false, \"reason\": \"what remains to be done\"}."
          }
        ]
      }
    ]
  }
}
```

For full configuration options, see [Prompt-based hooks](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) in the reference.
