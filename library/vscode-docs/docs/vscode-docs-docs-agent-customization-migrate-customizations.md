---
title: "Migrate customizations to the Copilot harness in VS Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Migrate customizations to the Copilot harness in VS Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations-2.md
---

# Migrate customizations to the Copilot harness in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migrate customizations to the Copilot harness in VS Code.

Move your existing Local customizations to the Copilot harness without losing the workflows you rely on. Use the migration list for supported file moves and conversions, then verify the result with a representative task before retiring the original setup.

Start with the path for your customization below. You don't need to complete every migration in this article. For answers about keeping Local available, MCP secrets, custom discovery paths, and agent tool names, see the migration FAQ.

The Local harness feature(local-harness) is deprecated and will be removed by February 2027. Complete your customization migration before then. For the broader workflow transition, including session continuity, organization rollout, and policy verification, follow [Move from Local to the Copilot harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-move-to-copilot.md).

> [!NOTE]
> This article covers migration to the Copilot harness. For the Claude or Codex harness, use the locations and formats in the provider documentation.
>
> Claude and Codex harnesses are disabled when [Copilot enterprise-managed settings apply](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md), unless your administrator explicitly permits them. Contact the IT team that deployed the settings to discuss access.

## Choose a migration path

| Existing customization | Destination or replacement | How to migrate | What to recheck |
|------------------------|----------------------------|----------------|-----------------|
| Workspace or profile MCP servers | Portable Copilot MCP configuration | Migrate compatible server entries. Review unsupported properties manually. | Authentication, available tools, enabled state, and sandbox settings |
| Workspace or user prompt files | Project or user skills | Convert prompt files. Use Migrate with Agent when the workflow also needs an agent or tool configuration. | Explicit invocation and any omitted agent, model, or tools properties |
| Agents and instructions in profile user data | Copilot user folders | Move user customizations. | Discovery and behavior in a new Copilot session |
| Files in configured search locations | Native workspace or user folders | Move files from configured locations. | Destination scope and duplicate active copies |
| Hooks in files, settings, agents, or plugins | Supported Copilot hook sources and scripts | Use Migrate with Agent for detected Local-format files, or migrate manually. No automatic hook conversion is available. | Event timing, script inputs and outputs, approvals, and failure paths |
| User-defined tool sets | Workflow-specific tool configuration | Replace tool-set references. | Required capabilities and tool restrictions |
| Chat participants | A publisher-provided replacement or a direct agent request | Replace participant workflows. | Service access, attached context, and expected results |

## Choose a migration path (cont. 1)

| Existing customization | Destination or replacement | How to migrate | What to recheck |
|------------------------|----------------------------|----------------|-----------------|
| Plugins or extension-provided customizations | A compatible installation | Manage these separately. | Publisher setup, harness compatibility, and required extensions |

Use the publisher guidance only if you maintain a participant implementation. Installing a replacement doesn't require you to build a plugin.
