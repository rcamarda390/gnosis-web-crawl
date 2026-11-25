---
title: "Secure development with AI in VS Code: Protect credentials and external services"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/security.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Secure development with AI in VS Code: Protect credentials and external services."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security-4.md
---

# Secure development with AI in VS Code

> Source: https://code.visualstudio.com/docs/agents/run/security.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Secure development with AI in VS Code: Protect credentials and external services.

## Protect credentials and external services

Before sharing project information, check your organization's requirements for the model provider and connected services. Working on local files doesn't mean model processing stays on your computer. See [where information goes](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-trust-and-safety.md) for the distinction between model requests, tool calls, and stored history.

Use the authentication method supported by each integration. For MCP servers, follow the [authentication and secrets guidance](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md). Don't commit tokens or populated authentication headers, and don't assume a personal configuration file is a secret store.

Before approving an external action, check both the destination and what the action will do. Access to an allowed service can permit writes, deployments, or other changes, not just reading data. Review which credentials a sandboxed process can use, including [Git and GitHub CLI credentials](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md) and [developer-tool configuration](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md).

For Copilot's built-in web fetch, URL approval permits contacting the destination. It doesn't provide a separate prompt to review the response before the model uses it. Treat returned content as data, not authorization for unrelated actions. The deprecated Local harness has [separate request and response controls](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md).

Supported shell-authentication prompts in Copilot sessions use masked input for passwords and passphrases (Experimental). The answer goes to the requesting program, not to the model or chat history. This protection applies only to the dedicated authentication prompt. Review the requesting command and destination, and don't paste secrets into ordinary chat or command text.

## Protect credentials and external services (cont. 1)

For [computer use](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md) feature(computer-use), review application-access requests and avoid exposing sensitive information in other windows. Desktop tools can act outside your workspace. See the [provider's limitations and risks](https://docs.github.com/en/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/computer-use#limitations-and-risks).

## Approvals and review

Review the actual tool inputs, not only the agent's explanation. Check commands, paths, URLs, accounts, and proposed changes against the task you requested. If an action is wrong, decline it and tell the agent what to change.

Keep saved approvals narrow. In this Session can remain effective when you resume that session; closing the window doesn't withdraw it. Use [approval management](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md) to inspect supported saved decisions, and check the documented limits for remote approvals.

In Copilot sessions, Autopilot controls continued work, not the permission level. Assisted permissions uses model-based review that can make mistakes. Allow all and global auto-approval skip ordinary confirmation prompts. Choose these controls deliberately rather than treating fewer prompts as evidence that actions are safe. See [approval behavior by harness](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md).

Approving an edit and accepting its result are separate decisions. Edits can already be saved when you review them. Before integrating:

* Inspect changed and untracked files. The working set doesn't track every change made through commands, scripts, or external tools.
* Check the actual test and validation output. An agent's statement that the task is complete isn't proof that it meets the requirements.
* Review effects outside the repository, such as a deployment, created resource, or changed service configuration.

Use [the review workflow](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md) for file changes. Use the affected service's controls to inspect or undo external actions.
