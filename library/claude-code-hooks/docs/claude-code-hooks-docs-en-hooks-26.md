---
title: "Hooks reference: HTTP response handling"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: HTTP response handling."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-25.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-27.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: HTTP response handling.

## HTTP response handling

HTTP hooks use HTTP status codes and response bodies instead of exit codes and stdout. To block the action when the request fails or returns a non-2xx status, set onFailure: "block". To block a tool call or deny a permission, return a 2xx response with a JSON body containing the appropriate decision fields.

After a non-blocking error, the action goes ahead unless the hook is one whose failure blocks the action. Except on events with their own failure contract in the per-event table, such as WorktreeCreate, you get these results for each response or failure:

* 2xx with an empty body: success, equivalent to exit code 0 with no output
* 2xx with a JSON object body: parsed using the same JSON output schema as command hooks. A body that fails schema validation is a non-blocking error
* 2xx with any other body, such as plain text: non-blocking error, handled the same as a non-2xx status. Claude Code doesn't add the text to Claude's context
* Non-2xx status: non-blocking error
* Connection failure: non-blocking error
* Timeout: the hook is canceled, as described under Timeouts

## JSON output

Exit codes only let you block or stay silent, but JSON output gives you finer-grained control. Instead of exiting with code 2 to block, exit 0 and print a JSON object to stdout. Claude Code reads specific fields from that JSON to control behavior, including decision control for blocking, allowing, or escalating to the user.

> [!NOTE]
>
> Choose one approach per hook: either use exit codes alone for signaling, or exit 0 and print JSON for structured control. For what happens when you mix them, see Exit code output.

Print nothing but the JSON object to stdout. For a hook that isn't async, other text there, such as a line your shell profile echoes at startup, keeps Claude Code from reading the object as JSON, and [Hook JSON has no effect](by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-guide.md) shows how to find and silence that text.

A hook's additionalContext, systemMessage, and initialUserMessage strings, and its plain stdout, are capped at 10,000 characters:

* Scope: Claude Code measures each string on its own, even when several hooks run for the same event. For JSON output, each field is measured separately; plain stdout is measured whole.
* Over the limit: except for PreCompact stdout, Claude Code saves the output to a file in the session directory. It replaces the output with the file path and a preview of up to the first 2,000 characters. A large valid Bash result is handled the same way, described under [Output limits](https://code.claude.com/docs/en/tools-reference.md#output-limits). Unlike that Bash ceiling, this cap has no setting or environment variable to raise it.
* Reading the file: Claude Code doesn't ask Claude to read the file, so keep anything Claude must always see within the cap.

The JSON object supports three kinds of fields:
