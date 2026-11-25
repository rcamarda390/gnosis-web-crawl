---
title: "Migrate customizations to the Copilot harness in VS Code: Compare configuration and script contracts (cont. 2)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Migrate customizations to the Copilot harness in VS Code: Compare configuration and script contracts (cont. 2)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations-10.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations-12.md
---

# Migrate customizations to the Copilot harness in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migrate customizations to the Copilot harness in VS Code: Compare configuration and script contracts (cont. 2).

## Compare configuration and script contracts (cont. 2)

| Area | Existing Local hook | Copilot migration action |
|------|---------------------|--------------------------|
| Tool input | tool_name, tool_input, and tool_use_id. | camelCase events use toolName and toolArgs. PascalCase PreToolUse can report names such as Read, Write, or Edit instead of runtime names. Inspect the actual tool arguments; names and schemas are not a one-to-one Local mapping. |
| Tool result | PostToolUse receives tool_response. | postToolUse receives toolResult; the compatible format uses tool_result. Rewrite result readers, not just input readers. |
| Tool decisions | Nested hookSpecificOutput.permissionDecision and optional updatedInput. | Use the documented top-level permissionDecision, permissionDecisionReason, and modifiedArgs. Return {} when there is no hook decision, rather than granting approval with allow. |
| Post-tool context | hookSpecificOutput.additionalContext. | Return top-level additionalContext. A post-tool hook runs after the action; it cannot undo the completed action. |
| Exit codes | Exit 2 is blocking. Other nonzero exits produce a nonblocking warning. | GitHub documents command preToolUse errors and nonzero exits as denying the tool, but timeouts as continuing through normal permissions. Other events have different failure behavior. Test each event's error path. |

For complete output and failure rules, see [Copilot decision control](https://docs.github.com/en/copilot/reference/hooks-reference#pretooluse-decision-control) and [command-hook exit codes](https://docs.github.com/en/copilot/reference/hooks-reference#exit-codes-for-command-hooks).

## Review event timing

Use this table to find the event that corresponds to the same point in the agent's workflow, not as a mechanical rename list. Changing a configured event from PascalCase to camelCase also changes its stdin payload.

| Local event | Copilot event | Behavior to verify |
|-------------|---------------|--------------------|
| SessionStart | sessionStart | Copilot includes new and resumed sessions. Do not assume source is always new. |
| UserPromptSubmit | userPromptSubmitted | Runs before the submitted prompt reaches the model. Verify any prompt-blocking behavior and the reason shown in chat. |
| PreToolUse | preToolUse | Runs before a tool executes. Verify the tool name, argument schema, and permission result. |
| PostToolUse | postToolUse | Runs after a successful tool. Copilot has a separate postToolUseFailure event. |
| PreCompact | preCompact | Copilot documents manual and automatic triggers. It is a notification, not a way to prevent compaction. |
| SubagentStart | subagentStart | Review the agent identity fields and which subagent types emit events. The hook reference excludes the built-in general-purpose agent. |
| SubagentStop | subagentStop | Review response and identity fields, block decisions, and continuation limits. |
| Stop | agentStop | The agent is finishing a turn. This is not sessionEnd, which indicates session termination. |
