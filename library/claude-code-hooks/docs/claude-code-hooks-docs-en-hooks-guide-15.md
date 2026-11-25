---
title: "Automate actions with hooks: Agent-based hooks"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks-guide.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Automate actions with hooks: Agent-based hooks."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide-14.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide-16.md
---

# Automate actions with hooks

> Source: https://code.claude.com/docs/en/hooks-guide.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Automate actions with hooks: Agent-based hooks.

## Agent-based hooks

> [!WARNING]
>
> Agent hooks are experimental. Behavior and configuration may change in future releases. For production workflows, prefer [command hooks](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md).

When verification requires inspecting files or running commands, use type: "agent" hooks. Unlike prompt hooks, which make a single LLM call, agent hooks spawn a subagent that can read files, search code, and use other tools to verify conditions before returning a decision.

Agent hooks use the "ok" / "reason" response format with a longer default timeout of 60 seconds and up to 50 tool-use turns. They don't support the prompt-hook impossible field. On ok: false, Claude Code handles an agent hook the way it handles a prompt hook with continueOnBlock: true on the same event, so on PreToolUse and PostToolUse the turn continues; agent hooks have no continueOnBlock field. See [agent hook configuration](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) for the fields, including the $ARGUMENTS placeholder that Claude Code replaces with the hook's JSON input.

This example verifies that tests pass before allowing Claude to stop:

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

Use prompt hooks when the hook input data alone is enough to make a decision. Use agent hooks when you need to verify something against the actual state of the codebase.

For full configuration options, see [Agent-based hooks](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) in the reference.

## HTTP hooks

Use type: "http" hooks to POST event data to an HTTP endpoint instead of running a shell command. The endpoint receives the same JSON that a command hook would receive on stdin, and returns results through the HTTP response body using the same JSON format.

HTTP hooks are useful when you want a web server, cloud function, or external service to handle hook logic, such as a team's shared audit service. The configuration below posts every successful tool call to a local logging service:

```json theme={null}
{
  "hooks": {
    "PostToolUse": [
      {
        "hooks": [
          {
            "type": "http",
            "url": "http://localhost:8080/hooks/tool-use",
            "headers": {
              "Authorization": "Bearer $MY_TOKEN"
            },
            "allowedEnvVars": ["MY_TOKEN"]
          }
        ]
      }
    ]
  }
}
```

Your endpoint responds with a JSON body in the same [output format](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) as command hooks, and Claude Code also checks the response status:

* 2xx status: to block a tool call, return the appropriate hookSpecificOutput fields in the body.
* Any other status, or the request fails: Claude Code reports a [non-blocking error](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) and lets the action continue, unless the hook is one [whose failure blocks the action](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md). To make a failed endpoint block the action, set [onFailure: "block"](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) on the hook.

Header values support environment variable interpolation using $VAR_NAME or ${VAR_NAME} syntax. Only variables listed in the allowedEnvVars array are resolved; all other $VAR references remain empty.

For full configuration options and response handling, see [HTTP hooks](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md) in the reference.

## Limitations

Keep these constraints in mind when designing hooks:
