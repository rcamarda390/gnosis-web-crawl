---
title: "Hooks reference: PreToolUse (cont. 8)"
category: docs
audience: agent
tags: ["claude-code-hooks"]
source_url: https://code.claude.com/docs/en/hooks.md
last_reviewed: 2026-11-25
verified_against: "code.claude.com snapshot 2026-11-25"
task: "Use Hooks reference: PreToolUse (cont. 8)."
relates_to:
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-45.md
  - by-subject/claude-code-hooks/docs/claude-code-hooks-docs-en-hooks-47.md
---

# Hooks reference

> Source: https://code.claude.com/docs/en/hooks.md · Verified against: code.claude.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Hooks reference: PreToolUse (cont. 8).

## PreToolUse (cont. 8)

On Claude Code v2.1.271 or later, a subagent that runs with the [SubagentHandback](https://code.claude.com/docs/en/tools-reference) tool, which Claude Code provides in [auto mode](https://code.claude.com/docs/en/permission-modes.md#eliminate-prompts-with-auto-mode), delivers its report through that tool rather than returning it as text. The content field of its completed result then carries a short note about that hand-back rather than the report itself. To read the report, match a PreToolUse or PostToolUse hook on SubagentHandback and read tool_input.message.

For background subagents, the tool returns when the task moves to the background, so tool_response carries no usage fields: a background launch returns immediately, and a foreground task that Claude Code backgrounds mid-run returns at that transition. It has status: "async_launched", agentId, description, prompt, outputFile, and resolvedModel.

On a completed response, resolvedModel names the model the subagent started on, which can differ from the model value in tool_input, such as when availableModels or another override applies. On an async_launched response, resolvedModel names the model in use when the agent moved to the background, so a swap that happened before backgrounding is reflected there.

##### AskUserQuestion

Asks the user one to four multiple-choice questions.

## PreToolUse (cont. 9)

| Field | Type | Example | Description |
| :- | :- | :- | :- |
| questions | array | [{"question": "Which framework?", "header": "Framework", "options": [{"label": "React", "description": "Component library"}, {"label": "Vue", "description": "Progressive framework"}], "multiSelect": false}] | Questions to present, each with a question string, short header, options array, and optional multiSelect flag |
| answers | object | {"Which framework?": "React"} | Optional. Maps question text to the selected option label. Multi-select answers join labels with commas. Claude doesn't set this field; supply it via updatedInput to answer programmatically |

##### ExitPlanMode

Presents a plan and asks the user to approve it before Claude leaves [plan mode](https://code.claude.com/docs/en/permission-modes.md#analyze-before-you-edit-with-plan-mode). Claude writes the plan to a file on disk before calling the tool, so the literal tool_input from the model is typically empty. Claude Code injects the plan content and file path before passing the input to hooks.

| Field | Type | Example | Description |
| :- | :- | :- | :- |
| plan | string | "## Refactor auth\n1. Extract..." | Plan content in Markdown. Injected from the plan file on disk |
| planFilePath | string | "/Users/.../plans/refactor-auth.md" | Path to the plan file. Injected |
| allowedPrompts | array | [{"tool": "Bash", "prompt": "run tests"}] | Deprecated. Claude Code accepts the field but ignores it. Before v2.1.205, it carried prompt-based permissions Claude requested to implement the plan |

In PostToolUse, tool_response is an object with plan and filePath fields holding the approved plan, plus internal status flags. Read tool_response.plan for the plan content rather than re-reading the file from disk.

#### PreToolUse decision control

## PreToolUse (cont. 10)

PreToolUse hooks can control whether a tool call proceeds. Unlike other hooks that use a top-level decision field, PreToolUse returns its decision inside a hookSpecificOutput object. This gives it richer control: four outcomes (allow, deny, ask, or defer) plus the ability to modify tool input before execution. To allow or rewrite a Monitor command, see Match Monitor commands.
