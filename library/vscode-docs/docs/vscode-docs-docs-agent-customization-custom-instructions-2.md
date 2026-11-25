---
title: "Use custom instructions in VS Code: Verify your instructions"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/custom-instructions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use custom instructions in VS Code: Verify your instructions."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-instructions-3.md
---

# Use custom instructions in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/custom-instructions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use custom instructions in VS Code: Verify your instructions.

## Verify your instructions

Test a small task where the rules affect the outcome. Use the same harness and repository throughout:

1. Run Chat: Open Customizations from the Command Palette (kb(workbench.action.showCommands)). Select Instructions and confirm that the file is listed. This checks discovery, not whether the agent follows the rules.
1. Start a new chat so the test doesn't depend on guidance from the conversation that created the instructions.
1. Ask for a small change without repeating the rules in the prompt. For the API example, ask the agent to add an endpoint using the project's existing patterns.
1. Check the response's References section, where available, for the instructions file. If you need more detail, [inspect the request in Agent Debug Logs](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-chat-debug-view.md).
1. Review the changes and tool activity. For the example, check where the handler was added, how it accesses data, and whether the agent ran the relevant tests.

If the result meets your goal, review and commit the instructions file so your team can use it. If not, identify whether the file was discovered, included, or followed before adding more rules.

For a complete before-and-after comparison and team rollout workflow, follow [Configure AI for your codebase](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-customize-copilot-guide.md).

## How instructions apply

Scope and activation answer different questions. Scope determines where guidance is available and who shares it. Activation determines when that guidance is included in a request.

| Scope | Use it for |
|-------|------------|
| Workspace or repository | Project conventions shared with contributors through source control |
| User | Personal preferences across projects, in a location supported by your harness |
| Organization | Centrally managed guidance for supported experiences |

Start with project instructions for rules that apply broadly. Use targeted instructions for guidance needed only in part of your codebase.

| Activation | How it works |
|------------|--------------|
| Project-wide | The harness includes guidance from its project instruction files. |
| File pattern | An .instructions.md file uses applyTo, or a Claude rules file uses paths, to match files the agent works with. |
| Task relevance | In Local sessions, a description lets the agent decide whether to read an instructions file for the task. This is separate from pattern matching. |
| Manual | Attach guidance for a particular request when automatic discovery or activation isn't appropriate. |

An instruction file such as AGENTS.md provides guidance to an existing agent. It doesn't define a [custom agent](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md). For a reusable multi-step workflow rather than coding conventions or project context, consider an [agent skill](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md). [Look for an existing skill in the Customization Marketplace](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md) before writing the workflow yourself. Keep repository-specific commands and conventions in your project instructions.
