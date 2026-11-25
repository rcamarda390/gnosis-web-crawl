---
title: "Hooks reference: How agent hooks work"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: How agent hooks work."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-84.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-86.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: How agent hooks work.

## How agent hooks work

When an agent hook fires:

1. Claude Code spawns a subagent with your prompt and the hook's JSON input
2. The subagent can use tools like Read, Grep, and Glob to investigate
3. After up to 50 turns, the subagent returns a structured { "ok": true/false } decision
4. Claude Code allows the action if ok is true. If ok is false, Claude Code handles the block the same way as a prompt hook with continueOnBlock: true on that event, as listed under Response schema

Agent hooks are useful when verification requires inspecting actual files or test output, not just evaluating the hook input data alone.

## Agent hook configuration

Set type to "agent" and provide a prompt string, using $ARGUMENTS as a placeholder for the hook input JSON. The configuration fields are the same as prompt hooks, except that agent hooks have a longer default timeout of 60 seconds and no continueOnBlock field.

The response schema is { "ok": true } to allow or { "ok": false, "reason": "..." } to block. On ok: false, Claude Code handles an agent hook the way it handles a prompt hook with continueOnBlock: true on the same event; agent hooks have no continueOnBlock field, and don't support the prompt-hook impossible field.

This Stop hook verifies that all unit tests pass before allowing Claude to finish:

```json theme={null}
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "agent",
            "prompt": "Verify that all unit tests pass. Run the test suite and check the results. $ARGUMENTS",
            "timeout": 120
          }
        ]
      }
    ]
  }
}
```

## Run hooks in the background

By default, hooks block Claude's execution until they complete. For long-running tasks like deployments, test suites, or external API calls, set "async": true to run the hook in the background while Claude continues working. Async hooks can't block or control Claude's behavior: response fields like decision, permissionDecision, and continue have no effect, because the action they would have controlled has already completed.

## Configure an async hook

Add "async": true to a command hook's configuration to run it in the background without blocking Claude. This field is only available on type: "command" hooks.

This hook runs a test script after every Write tool call. Claude continues working immediately while run-tests.sh executes. When the script finishes, its output is delivered on the next conversation turn:

```json theme={null}
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Write",
        "hooks": [
          {
            "type": "command",
            "command": "/path/to/run-tests.sh",
            "async": true
          }
        ]
      }
    ]
  }
}
```

Once an async hook is running in the background, Claude Code doesn't enforce timeout on it. Claude Code still enforces timeout on a hook you run with asyncRewake.

Claude Code delivers an async hook's results only while the session runs:

* In [non-interactive mode](https://code.claude.com/docs/en/headless.md) with the -p flag, Claude Code kills any async hook still running at teardown and finalizes it with outcome cancelled
* If your hook's work must outlive a claude -p session, start a fully detached process from it
