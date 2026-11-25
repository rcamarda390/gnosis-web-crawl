---
title: "Choose an agent harness: Does running locally mean the language model runs on my machine?"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/agent-harnesses.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Choose an agent harness: Does running locally mean the language model runs on my machine?."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses-6.md
---

# Choose an agent harness

> Source: https://code.visualstudio.com/docs/agents/run/agent-harnesses.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Choose an agent harness: Does running locally mean the language model runs on my machine?.

## Does running locally mean the language model runs on my machine?

No. The harness coordinates the session and its tools, but the language model can run elsewhere. A session that edits files and runs commands on your machine can still send model requests to a hosted service. The Local harness name feature(local-harness) does not mean that the model runs locally or that the session works offline. Learn how [harnesses differ from models and execution environments](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-agent-harnesses.md).

## Does selecting a different model change the harness?

No. Selecting a model changes the model used within the current harness. For example, selecting a Claude model in a Copilot session does not switch to the Claude harness. Changing the agent role, such as Ask or Agent, also does not change the harness. To check which harness you are using, see Identify your current harness.

## Can I continue an existing Local session with Copilot?

Yes. In the Local session's chat input, open the Session Target dropdown and select Copilot. The handoff carries the conversation history and context to the destination session, but the available tools, permissions, and models might change. See Hand off from a Local harness session.

## Related resources

* [Manage agent sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md), including [continuing in the terminal](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-sessions-manage-sessions.md).
* [Remote agent access through GitHub environments, SSH, or dev tunnels](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md)
* [Approvals and permissions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md)
