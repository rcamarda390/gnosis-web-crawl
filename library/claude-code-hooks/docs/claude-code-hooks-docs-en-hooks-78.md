---
title: "Hooks reference: PreModelSwitch (cont. 4)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: PreModelSwitch (cont. 4)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-77.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-79.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: PreModelSwitch (cont. 4).

## PreModelSwitch (cont. 4)

```json theme={null}
{
  "hookSpecificOutput": {
    "hookEventName": "PreModelSwitch",
    "permissionDecision": "ask",
    "permissionDecisionReason": "Switching now re-sends about 180k tokens to the new model. Continue?"
  }
}
```

When multiple PreModelSwitch hooks return different decisions, precedence is deny > ask > allow.

Claude Code shows the user any systemMessage your hook returns regardless of the decision, so a cost-report hook can return {"systemMessage": "..."} and exit 0.

#### PreModelSwitch timeouts and other exit codes

A PreModelSwitch hook that doesn't respond before its timeout blocks the switch. The default timeout for this event is 30 seconds.

An exit code other than 0 or 2 without valid JSON output is a non-blocking error, so the switch goes ahead, except for hooks whose failure blocks it.

## PostModelSwitch

Runs after the session's model changes. Use it to give Claude model-specific guidance without editing every CLAUDE.md, for example an organization-wide instruction that applies on certain models.

PostModelSwitch requires Claude Code v2.1.251 or later. It can't block, because the model has already changed. Claude Code runs PostModelSwitch hooks after any of these changes:

* A switch you or a client requested
* An [automatic model fallback](https://code.claude.com/docs/en/model-config.md#automatic-model-fallback), which changes the session's model
* A setting such as [opusplan](https://code.claude.com/docs/en/model-config#opusplan-model-setting) entering or leaving plan mode
* Claude Code restoring the model when you resume a session

Claude Code doesn't run PostModelSwitch hooks when a model from a [fallback model chain](https://code.claude.com/docs/en/model-config.md#fallback-model-chains) serves a turn, because that substitution lasts one turn and leaves the session's model unchanged.

The matcher follows the same rules as PreModelSwitch: Claude Code compares it against the canonical name of the model the session switched to.

This example adds guidance whenever the session's model changes to any Opus model:

```json theme={null}
{
  "hooks": {
    "PostModelSwitch": [
      {
        "matcher": ".*opus.*",
        "hooks": [
          {
            "type": "command",
            "command": "echo 'On Opus, delegate implementation work to subagents and keep this conversation for planning and review.'"
          }
        ]
      }
    ]
  }
}
```

To confirm the hook works, switch to an Opus model from a session running a different model, for example run /model opus from a Sonnet session, then ask Claude what guidance it has about the current model.

#### PostModelSwitch input

## PostModelSwitch (cont. 1)

PostModelSwitch hooks receive the same fields as PreModelSwitch, with hook_event_name set to "PostModelSwitch" and two more source values: "auto" for an automatic fallback or other change Claude Code made on its own, and "resume" for the model restored when you resume a session.

requested_model is null when source is "auto". When source is "resume", it is the saved model setting Claude Code restored.

#### PostModelSwitch decision control

Claude Code takes your hook's plain-text stdout on exit 0, or additionalContext from JSON output, and delivers it to Claude with the next request after the switch. In addition to the JSON output fields available to all hooks, you can return:

| Field | Description |
| :- | :- |
| additionalContext | String added to Claude's context with the next request. See Add context for Claude |

If the hook hasn't finished within five seconds after you send the next prompt, Claude Code sends that request without the output and attaches it to the following request instead. If the model changes several times before the next request, Claude Code delivers only the output for the last switch's target model.
