---
title: "Choose an agent harness: Compare agent harnesses (cont. 2)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/agent-harnesses.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Choose an agent harness: Compare agent harnesses (cont. 2)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses-3.md
---

# Choose an agent harness

> Source: https://code.visualstudio.com/docs/agents/run/agent-harnesses.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Choose an agent harness: Compare agent harnesses (cont. 2).

## Compare agent harnesses (cont. 2)

For Agent Host sessions managed by desktop VS Code on your machine, keep the application running. Closing an editor window is different from quitting the application. Tools provided by a window also require that window to stay connected.

Changing the model or agent role does not change the harness. For example, selecting a Claude model in a Copilot harness session still uses the Copilot harness. Opening the same session in another supported interface also keeps its harness.

A session can group chats that use different harnesses with [mixed-harness chats](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md) feature(mixed-harness-chats). This starts a separate conversation on the chosen harness rather than handing off an existing conversation.

Local feature(local-harness) is a harness name, not a synonym for running on your machine. The Copilot, Claude, and Codex harnesses can also run on your machine.

Available models depend on the harness and how you [access models](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md), such as through a GitHub Copilot subscription, another supported account, or your own API key. Harness-specific customizations, including [hooks](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-hooks.md), follow the selected harness.

> [!NOTE]
> Claude and Codex harnesses are disabled when [Copilot enterprise-managed settings apply](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md), including managed permission or sandbox settings, unless your administrator explicitly permits them. Contact the IT team that deployed the settings to discuss access. If you don't know the owner, ask your IT help desk to find the responsible administrator.

## Select a harness

Select a harness before you submit the first prompt for a session:

1. [Open the Chat view](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md) or [open the Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md).

1. Select New Chat (+) in the Chat view, or select New in the Agents window.

1. In the Agents window, select the folder or GitHub repository for the session.

1. Open the Session Target UI control and select an available harness or the Cloud target.

Screenshot showing the Session Target UI control in the Agents window.

The control only lists targets whose requirements are met in the current window.

## Choose a built-in agent

After selecting a harness, choose an available built-in agent from the agent picker. The available built-in agents depend on the harness:

| Harness | Built-in agents |
|---------|----------------|
| Copilot | <ul><li>Ask answers questions and researches your codebase without making changes. It only uses read-only tools and can't edit files or run state-changing commands.</li><li>Agent implements changes and validates the result.</li><li>[Plan](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-planning.md) researches a task and creates an implementation plan for you to review. Invoke it with /plan.</li></ul> |
| Local feature(local-harness) | <ul><li>Ask answers questions without changing your code.</li><li>Agent implements changes and validates the result.</li><li>Plan researches a task and creates an implementation plan for you to review.</li></ul> |

Switching agents doesn't change the harness. You can also select [custom agents](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-custom-agents.md) from the same picker. In the Copilot harness, [Autopilot](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md) is a mode with its own workflow, not an additional built-in agent.

<a name="choose-code-isolation"></a>

Your harness choice is separate from where the session changes code. For supported sessions in either interface, [choose between a folder and a worktree](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-worktrees.md). In the Agents window, you can also [run a session in a Dev Container](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md).
