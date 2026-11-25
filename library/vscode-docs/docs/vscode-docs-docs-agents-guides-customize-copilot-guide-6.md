---
title: "Configure AI for your codebase: Hooks for event-driven actions"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/customize-copilot-guide.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Configure AI for your codebase: Hooks for event-driven actions."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-customize-copilot-guide.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-customize-copilot-guide-5.md
---

# Configure AI for your codebase

> Source: https://code.visualstudio.com/docs/agents/guides/customize-copilot-guide.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configure AI for your codebase: Hooks for event-driven actions.

## Hooks for event-driven actions

Use a hook when a command should run at a supported event, such as recording a tool call or running a formatter after a tool completes. Unlike an instruction or skill, the hook is invoked by the runtime at that event rather than relying on the model to request the action.

Keep ordinary build and quality checks in your existing automation. Add a hook only when running a command at a specific agent event matters, reusing existing scripts or checks where possible.

Hooks run code, and their event formats, permissions, and failure behavior depend on the harness. Review the script and its dependencies before enabling it. For setup and a connected configuration-and-script example, see [Configure agent hooks](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md). Hooks complement project guidance; they don't replace it or guarantee that the model follows other instructions.

Before building a reusable workflow or role, [browse customization marketplaces](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md) for an existing skill or plugin. Plugins package related customizations so you can adopt them together. Review the publisher, included files, and supported harness before installing because a plugin can include scripts or servers that run code. Keep repository-specific rules in your project's instructions rather than duplicating a plugin's workflow. For more on how instructions, agents, skills, and hooks fit together, see [Agent customization](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-customization.md).

## Try and refine your guidance

Choose a small task affected by the rule or role you added. For the API example, this could be adding a handler in the right layer, writing a test that reuses the shared setup, or explaining a request flow.

1. Save the customization and start a fresh chat with the same harness and repository. Confirm that the file appears in the Agent Customizations editor.
1. Repeat the task without restating the saved instructions in your prompt. Use a matching file for scoped guidance, select the custom agent for a role, or explicitly invoke a skill for its workflow.
1. Check References, where available, or [inspect the request](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-chat-debug-view.md) if it is unclear whether the instructions were included.
1. Compare the actual changes and tool activity with the earlier result. Keep the model, task, and relevant context consistent where practical. Check file placement, reused patterns, and command output, not only the agent's summary.

Discovery, inclusion, and following the guidance are different checks. If a file is missing or not included, [troubleshoot the customization](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-troubleshooting.md) before adding more instructions. If it is included but the result misses your goal, clarify one relevant rule and repeat the task.

Stop when the guidance addresses the need. More instructions consume context and can introduce conflicts. For a broader comparison of quality, reliability, and resource use, follow the [usage optimization loop](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-optimize-usage.md).

Keep useful customizations in version control with their supporting files, and update them when your project's structure or conventions change.
