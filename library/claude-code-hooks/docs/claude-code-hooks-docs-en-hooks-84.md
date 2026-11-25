---
title: "Hooks reference: Response schema (cont. 1)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: Response schema (cont. 1)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-83.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-85.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: Response schema (cont. 1).

## Response schema (cont. 1)

* Stop and SubagentStop: the reason is fed back to Claude as its next instruction and the turn continues, unless the response also sets impossible: true, in which case Claude Code allows the stop and the turn ends
* PreToolUse: the tool call is denied; by default the turn ends and the deny reason appears in the chat as a warning line. Set continueOnBlock: true to instead return the reason to Claude as the tool error so it can adjust and continue, equivalent to a command hook's permissionDecision: "deny"
* PostToolUse: by default the turn ends and the reason appears in the chat as a warning line. Set continueOnBlock: true to feed the reason back to Claude and continue the turn instead
* PostToolBatch, UserPromptSubmit, and UserPromptExpansion: the turn ends and the reason appears as a warning line. These events end the turn on decision: "block" regardless of continue
* PostToolUseFailure and TaskCreated: the reason is returned to Claude as a tool error and the turn continues, regardless of continueOnBlock
* TaskCompleted on a TaskUpdate call: Claude receives the reason as the tool result and the turn continues, regardless of continueOnBlock
* TeammateIdle, and TaskCompleted at the end of a teammate's turn: by default the teammate goes idle and the reason appears in its transcript. Set continueOnBlock: true to send the reason to the teammate and keep it working
* PermissionRequest: ok: false doesn't deny the request. To deny an approval from a hook, use a command hook returning hookSpecificOutput.decision.behavior: "deny"
* PermissionDenied: ok: false has no effect because the denial already happened. The only output this event reads is hookSpecificOutput.retry, which prompt and agent hooks can't set. They run on this event, but their output is discarded. Use a command hook to return retry

## Response schema (cont. 2)

If you need finer control on any event, use a command hook with the per-event fields described in Decision control.

## Check multiple conditions before stopping

This Stop hook uses a detailed prompt to check three conditions before allowing Claude to stop. SubagentStop hooks use the same format to evaluate whether a [subagent](https://code.claude.com/docs/en/sub-agents.md) should stop. If the model returns "ok": false because the condition isn't met yet, Claude continues working with the provided reason as its next instruction:

```json theme={null}
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "prompt",
            "prompt": "You are evaluating whether Claude should stop working. Context: $ARGUMENTS\n\nAnalyze the conversation and determine if:\n1. All user-requested tasks are complete\n2. Any errors need to be addressed\n3. Follow-up work is needed\n\nRespond with JSON: {\"ok\": true} to allow stopping, or {\"ok\": false, \"reason\": \"your explanation\"} to continue working.",
            "timeout": 30
          }
        ]
      }
    ]
  }
}
```

## Agent-based hooks

> [!WARNING]
>
> Agent hooks are experimental. Behavior and configuration may change in future releases. For production workflows, prefer command hooks.

Agent-based hooks (type: "agent") are like prompt-based hooks but with multi-turn tool access. Instead of a single LLM call, an agent hook spawns a subagent that can read files, search code, and inspect the codebase to verify conditions. Agent hooks support the same events as prompt-based hooks, except PermissionRequest.
