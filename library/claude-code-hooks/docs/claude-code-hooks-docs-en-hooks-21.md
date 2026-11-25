---
title: "Hooks reference: Exit code output (cont. 4)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: Exit code output (cont. 4)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-20.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-22.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: Exit code output (cont. 4).

## Exit code output (cont. 4)

With this script registered as a PreToolUse hook on Bash, a command that starts with rm is blocked, and Claude receives the hook's stderr as the tool's error, prefixed with the event name, the tool name, and the hook's command:

```text theme={null}
PreToolUse:Bash hook error: [${CLAUDE_PROJECT_DIR}/.claude/hooks/no-rm.sh]: Blocked: rm commands are not allowed
```

#### Other exit codes

A <hook name> hook error notice with Failed with non-blocking status code: means your hook didn't exit 0 or 2 and its stdout was plain text or empty. The run is a non-blocking error, so your hook didn't stop the action. If the notice cuts off your stderr, turn on debug logging as Debug hooks describes and rerun the hook.

For example, when a PreToolUse hook on Bash prints something broke to stderr and exits 1, the PreToolUse:Bash hook error notice carries this line:

```text theme={null}
Failed with non-blocking status code: something broke
```

If the notice carries the shell's No such file or directory message, as in the following line, the hook never ran, for example because its script path doesn't exist:

```text theme={null}
Failed with non-blocking status code: /bin/sh: /path/to/hook.sh: No such file or directory
```

If the path is wrong, correct it where the hook is configured. In shell form, when the script path doesn't exist or isn't executable, the shell exits with a code like 127 and the notice carries the interpreter's message. Unless the hook is one whose failure blocks the action, a hook that can't start is a non-blocking error too.

When you set up a policy hook, watch for this notice on its first run, because a mistyped path in settings.json means the hook never runs. To block the action when the hook can't start, set onFailure: "block".

## Exit code output (cont. 5)

> [!WARNING]
>
> Exit code 1 without valid JSON output is a non-blocking error unless the hook is one whose failure blocks the action, even though 1 is the conventional Unix failure code. If your hook is meant to enforce a policy, use exit 2.

#### Timeouts

Apart from a command hook you run with async: true, Claude Code cancels a command, http, or mcp_tool hook that reaches its timeout, discarding the hook's output, so on most events a timed-out hook renders no decision. On PreModelSwitch, a hook canceled at its timeout blocks the model switch.

On PreToolUse, a timed-out command, http, or mcp_tool hook doesn't block the tool call, except for hooks whose failure blocks the action. The call continues through the normal [permission flow](https://code.claude.com/docs/en/permissions.md), so don't count on a stalled hook to act as a gate. To block the call when the hook times out, set onFailure: "block". An [Agent SDK callback hook](https://code.claude.com/docs/en/agent-sdk/hooks.md) that exceeds its timeout blocks the tool call.

> [!NOTE]
>
> If you use Code Mode, timeouts on PreToolUse work differently. See [Tool call refused by a hook](https://code.claude.com/docs/en/code-mode.md#tool-call-refused-by-a-hook).

#### Hooks that start a background process

A hook can start a long-running program, such as a dev server, and leave it running while the session continues. In the hook's script or shell form command:

* Run the program in the background
* Redirect its stdout and stderr. For example, the Bash command npm run dev > dev-server.log 2>&1 & sends both to a file. If you don't redirect them, a hook that isn't async takes up to 10 seconds to finish after its own process exits.
