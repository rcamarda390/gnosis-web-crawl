---
title: "Move from the Local to the Copilot harness: Review customizations and integrations"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/move-to-copilot.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Move from the Local to the Copilot harness: Review customizations and integrations."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-move-to-copilot.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-move-to-copilot-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-move-to-copilot-4.md
---

# Move from the Local to the Copilot harness

> Source: https://code.visualstudio.com/docs/agents/run/move-to-copilot.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Move from the Local to the Copilot harness: Review customizations and integrations.

## Review customizations and integrations

Selecting Copilot doesn't convert every customization. Open Chat: Open Customizations, select Migrations, and review the detected items. Follow [Migrate customizations to the Copilot harness](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md) for file locations, supported conversions, and manual steps.

Use this compatibility checklist for the workflows you need:

| Check | What to verify |
|-------|----------------|
| Prompt files | Convert recurring prompts to skills. Recheck agent, model, and tool choices that the conversion doesn't preserve. |
| Personal agents, instructions, and skills | Review profile storage and configured search locations. Use the Copilot harness's native locations for workflows that must work without the editor. |
| Hooks | Review the supported events, script inputs and outputs, and failure behavior. Hooks have no automatic conversion. |
| MCP servers and authentication | Verify server configuration, authorization, tools, and sandbox behavior. Input prompts and stored editor secrets don't automatically transfer. |
| Built-in and extension tools | Check the tools available in the Copilot session. Extension tools require an editor window where the extension is running. |
| Terminal environment | Verify that the agent's shell can run the commands your workflow needs. See [shell initialization](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md) to configure the supported environment setup. |
| Tool sets and chat participants | Replace Local-specific aliases and participant workflows with supported tools, agents, skills, or publisher integrations. |

For MCP servers that use ${input:...} or ${command:...}, review [authentication and secret limitations](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md) before moving configuration. Don't replace a secret placeholder with a literal credential in a shared or personal configuration file.

## Review customizations and integrations (cont. 1)

Original and migrated files don't synchronize. Keep backups until you verify the result, and avoid leaving duplicate active copies. Migrate performs supported file moves and conversions. Migrate with Agent feature(user-customization-migration) starts an agent-led conversation to adapt the workflow and uses Copilot credits.

## Continue an existing Local conversation

If you need context from an existing conversation, open the Local session in the editor. In its chat input, open Session Target and select Copilot. The handoff carries the conversation history and context to the destination session. Review the available model, tools, and permissions before continuing, because they can differ between harnesses. This is not a two-way harness switch. See [hand off from Local](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md).

When organization policy requires the Copilot harness, opening an unarchived Local conversation can move it automatically instead. The result depends on whether the host supports conversation import:

* With import support, the move preserves your history and unsent draft. The original Local conversation is archived as read-only.
* Without import support, Continue in Copilot starts a new conversation with the transcript attached as context and preserves your unsent draft. The original remains available.

Neither option submits a prompt automatically.

If earlier work doesn't appear, check the original workspace, execution host, and Archived or Done filters before treating it as lost. Local sessions are editor-only. Follow [find a missing session](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md), and report a blocker if the history or draft is unavailable.
