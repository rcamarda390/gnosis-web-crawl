---
title: "Custom agents in VS Code: Handoffs (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/custom-agents.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Custom agents in VS Code: Handoffs (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents-4.md
---

# Custom agents in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/custom-agents.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Custom agents in VS Code: Handoffs (cont. 1).

## Handoffs (cont. 1)

Set send: true to submit the handoff prompt automatically. For all properties, including selecting a model for the next step, see the [handoff field reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference.md).

Handoffs switch the active agent in your conversation. To delegate work without switching the main agent, [request a subagent](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-subagents.md).

## Troubleshoot custom agents

Identify whether the problem is discovery, configuration, or the result before changing the agent's instructions.

| What you observe | What to check |
|------------------|---------------|
| The file isn't listed in the Agent Customizations editor. | Confirm the selected harness, [file name and location](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference.md), and repository folder. A new worktree might not contain your uncommitted agent file. |
| The file is listed, but the agent isn't in the dropdown. | Check frontmatter errors and whether user-invocable is false. See picker visibility. |
| Sending is blocked because no required model is available. | Check the agent's model list and your access to those models. Select another agent, or edit the agent to use an available model or model-policy: preferred. |
| The agent has unexpected tools or can't use a required tool. | Check the tool names supported by the selected harness and review actual tool activity. Editor completions don't prove runtime availability. For Local, also check whether a [prompt file overrides the tool list](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference.md). |
| The agent is selected, but the result doesn't follow its role. | Check for vague or conflicting instructions. Clarify one rule and repeat the task in a new chat. Don't add more tools unless the task needs them. |

For unresolved problems, [inspect chat interactions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-troubleshooting.md) to compare the request, instructions, and tool activity. File discovery alone doesn't establish that the agent follows the intended guidance.

## Related resources

* [Custom agent file reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-agent-file-reference.md)
* [Configure AI for your codebase](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-customize-copilot-guide.md)
* [Create and use a reusable subagent](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-subagents.md)
