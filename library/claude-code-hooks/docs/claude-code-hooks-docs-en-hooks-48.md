---
title: "Hooks reference: PreToolUse (cont. 13)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: PreToolUse (cont. 13)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-47.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-49.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: PreToolUse (cont. 13).

## PreToolUse (cont. 13)

> [!NOTE]
>
> PreToolUse previously used top-level decision and reason fields, but these are deprecated for this event. Use hookSpecificOutput.permissionDecision and hookSpecificOutput.permissionDecisionReason instead. The deprecated values "approve" and "block" map to "allow" and "deny" respectively. Other events like PostToolUse and Stop continue to use top-level decision and reason as their current format.

#### PreToolUse updatedInput in auto mode

When your hook returns updatedInput with no permissionDecision in [auto mode](https://code.claude.com/docs/en/permission-modes.md#eliminate-prompts-with-auto-mode), Claude Code can deny the changed call. [The server reviewed](https://code.claude.com/docs/en/permission-modes.md#server-side-classifier-review) the input Claude wrote, not the input your hook returned. In interactive terminal sessions and VS Code sessions on a direct connection to the Anthropic API, the denial includes this text:

```text theme={null}
a hook changed this call's input after auto mode reviewed it
```

After a denial with this text, Claude can issue the changed call again so that the server reviews it. If Claude repeats the changed input exactly in its next response, your hook still runs:

* It can deny the call or send it to the permission prompt
* Any updatedInput it returns is dropped, so what runs is what the server reviewed

You don't need to change your hook for this denial unless [Claude tells you in its reply that auto mode couldn't check the call](https://code.claude.com/docs/en/errors.md#hook-changed-input-after-review).

In the sessions that show this text, a command hook in settings or a plugin's hooks file can change Bash, PowerShell, Monitor, Edit, Write, and NotebookEdit calls without this denial. The denial can still appear, such as when any hook changed an earlier call in the same Claude response or a Bash command asks to run outside the sandbox.

#### PreToolUse ask decisions in auto mode

## PreToolUse (cont. 14)

In [auto mode](https://code.claude.com/docs/en/permission-modes.md#eliminate-prompts-with-auto-mode), a PreToolUse hook's "ask" normally sends the tool call to the permission prompt, and the [classifier](https://code.claude.com/docs/en/permission-modes.md#how-the-classifier-evaluates-actions) doesn't decide it. Some calls take a different path:

* Calls that Claude Code's own checks flag too: these include writes to [protected paths](https://code.claude.com/docs/en/permission-modes.md#protected-paths) and commands that ask to [run outside the sandbox](https://code.claude.com/docs/en/sandboxing.md#the-unsandboxed-retry-escape-hatch). The classifier can deny one of these calls before any prompt appears. If it approves, the call normally still goes to the prompt.
* SubagentHandback calls: this tool delivers a subagent's report. No prompt appears for it, and the call runs even if the classifier objects.

To stop a SubagentHandback call, return "deny". Claude Code then tells the subagent, up to three times, that its report wasn't delivered and to call the tool again. If your hook keeps denying, the subagent ends without delivering a report through this tool, and the conversation waiting on it gets a note saying so.

#### Tools that require user interaction

AskUserQuestion and ExitPlanMode require user interaction. In [non-interactive mode](https://code.claude.com/docs/en/headless.md) with the -p flag, Claude Code offers them only when the run has a [permission host](https://code.claude.com/docs/en/headless.md#turn-off-permission-prompts-in-unattended-runs) to receive the prompt, such as an Agent SDK canUseTool callback.

A PreToolUse hook satisfies that requirement when it does the following:

1. Reads the tool's input from stdin
2. Collects the answer through your own UI
3. Returns permissionDecision: "allow" together with updatedInput that holds the answer, so the tool runs without prompting

Returning "allow" alone is not sufficient for these tools.
