---
title: "Hooks reference: Prompt-based hooks"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: Prompt-based hooks."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-82.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-84.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: Prompt-based hooks.

## Prompt-based hooks

In addition to command, HTTP, and MCP tool hooks, Claude Code supports prompt-based hooks (type: "prompt") that use an LLM to evaluate whether to allow or block an action, and agent hooks (type: "agent") that spawn an agentic verifier with tool access. Not all events support every hook type.

Events that support all five hook types (command, http, mcp_tool, prompt, and agent):

* PermissionDenied
* PostToolBatch
* PostToolUse
* PostToolUseFailure
* PreToolUse
* Stop
* SubagentStop
* TaskCompleted
* TaskCreated
* TeammateIdle
* UserPromptExpansion
* UserPromptSubmit

PermissionRequest supports command, http, mcp_tool, and prompt hooks but not agent hooks. If you configure an agent hook on this event, Claude Code skips it and the permission flow proceeds unchanged. To allow or deny from a hook, return the decision object from a command or HTTP hook.

Events that support command, http, and mcp_tool hooks but not prompt or agent:

* ConfigChange
* CwdChanged
* DirectoryAdded
* Elicitation
* ElicitationResult
* FileChanged
* InstructionsLoaded
* MessageDisplay
* Notification
* PostCompact
* PostModelSwitch
* PreCompact
* PreModelSwitch
* PreSkillShellCommand
* SessionEnd
* StopFailure
* SubagentStart
* WorktreeCreate
* WorktreeRemove

Setup supports only command hooks. SessionStart supports only command and mcp_tool hooks, and MCP tool hook fields describes when its mcp_tool hooks run.

## How prompt-based hooks work

Instead of executing a Bash command, prompt-based hooks:

1. Send the hook input and your prompt to a Claude model, by default the one Claude Code uses for [background functionality](https://code.claude.com/docs/en/model-config.md#environment-variables)
2. The LLM responds with structured JSON containing a decision
3. Claude Code processes the decision automatically

## Prompt hook configuration

Set type to "prompt" and provide a prompt string instead of a command. Use the $ARGUMENTS placeholder to inject the hook's JSON input data into your prompt text.

In a prompt or agent hook, you can write the prompt as a rule about what to block or allow, such as "Block any Bash command that reads .env files", or as a condition that must hold, such as "All unit tests pass".

This Stop hook asks the LLM to evaluate whether all tasks are complete before allowing Claude to finish:

```json theme={null}
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "prompt",
            "prompt": "Evaluate if Claude should stop: $ARGUMENTS. Check if all tasks are complete."
          }
        ]
      }
    ]
  }
}
```

| Field | Required | Description |
| :- | :- | :- |
| type | yes | Must be "prompt" |
| prompt | yes | The prompt text to send to the LLM. Use $ARGUMENTS as a placeholder for the hook input JSON. If $ARGUMENTS is not present, input JSON is appended to the prompt |
| model | no | Model to use for evaluation. Defaults to the model Claude Code uses for [background functionality](https://code.claude.com/docs/en/model-config.md#environment-variables) |
| timeout | no | Timeout in seconds. Default: 30 |
| continueOnBlock | no | On the events it applies to, true feeds an ok: false reason back to Claude and continues instead of ending the turn. Default: false. See Response schema for per-event behavior |

## Response schema

The LLM must respond with JSON containing:

```json theme={null}
{
  "ok": true | false,
  "reason": "Explanation for the decision",
  "impossible": true | false
}
```

| Field | Description |
| :- | :- |
| ok | true to allow. For false, see the per-event behavior below |
| reason | Required when ok is false |
| impossible | Optional. The model returns it with ok: false when it judges the condition can never be satisfied. On Stop and SubagentStop, Claude Code then lets the turn end instead of feeding the reason back. Agent hooks and other events ignore it |

What happens on ok: false depends on the event:
