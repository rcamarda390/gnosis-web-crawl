---
title: "Migrate customizations to the Copilot harness in VS Code: Replace tool sets"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Migrate customizations to the Copilot harness in VS Code: Replace tool sets."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations-14.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations-16.md
---

# Migrate customizations to the Copilot harness in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migrate customizations to the Copilot harness in VS Code: Replace tool sets.

## Replace tool sets

User-defined tool sets are deprecated and are not supported in the Copilot harness. A tool-set file groups existing tools under a reusable name; it does not implement the tools. Move the tool selection, not the file.

> [!NOTE]
> Tool-set files remain a Local harness feature(local-harness) compatibility feature. Tool groups displayed in the Copilot Tools tab and supported built-in tool aliases are separate from user-defined tool-set files.

Choose a replacement based on why you used the tool set:

| Previous use | Replacement |
|--------------|-------------|
| Select the same capabilities for a recurring role | Specify the supported tools directly in a [custom agent's tools property](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference.md). |
| Control which editor-provided tools are available | Manage tool availability in the [Agent Customizations editor's Tools tab](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md). This selection persists in your profile; it is not a per-request tool-set alias. |
| Attach a named group to a prompt, such as #reader | Describe the task and select the relevant custom agent. A user-defined #reader alias has no direct replacement. |
| Share a workflow and its external integrations | Package the workflow as a skill and its tools as an MCP server in an [agent plugin](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md). A plugin packages capabilities; it does not recreate a tool-set alias or enforce a tool allow-list. |

To replace an existing tool set:

## Replace tool sets (cont. 1)

1. Open its .toolsets.jsonc file and list the tools it contains. Expand references to other tool sets.
1. Find uses of the set in custom-agent tools lists, prompt files, and prompt text. Convert prompt files to skills by following prompt file migration.
1. In a Copilot harness session, review the available tools in the Tools tab. Match each old tool to the capability you need. Do not assume Local tool IDs have identical Copilot equivalents.
1. Configure the replacement custom agent with supported tool names. Keep workflow instructions in the agent or skill, rather than copying the tool-set JSON into it.
1. Test the workflow and inspect the tools it actually uses before removing the original set.

For example, a reader set might combine code search, symbol usages, diagnostics, and source control changes. Create a review agent with the corresponding available tools, rather than copying reader into its tools list. If a capability depends on an extension, keep the extension installed and the editor connected. If no equivalent tool is available, adapt the workflow to consume explicitly attached context, add an appropriate integration, or document the missing capability.

> [!IMPORTANT]
> A skill's instructions do not replace a tool allow-list. Converting a prompt to a skill does not preserve its tools selection. Tool availability is also separate from [permissions and approvals](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md).

## Replace chat participants

Chat participants, including extension-provided @participant integrations, are deprecated and are not supported in the Copilot harness. The Chat Participant API remains available for Local harness feature(local-harness) compatibility, but new integrations should not depend on it.
