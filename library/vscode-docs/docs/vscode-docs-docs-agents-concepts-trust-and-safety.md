---
title: "Understand trust and safety for AI agents"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/concepts/trust-and-safety.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Understand trust and safety for AI agents."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-trust-and-safety-2.md
---

# Understand trust and safety for AI agents

> Source: https://code.visualstudio.com/docs/agents/concepts/trust-and-safety.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Understand trust and safety for AI agents.

Agents can change files and act on external systems, so using them requires more than checking the final answer. Visual Studio Code provides controls for limiting actions and reviewing results.

This article explains AI limitations, where information goes, and how approvals, trust, and isolation work together. Use it to understand the protections you need before following the [security setup guidance](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security.md).

<div class="docs-action" data-show-in-doc="false" data-show-in-sidebar="true" title="Learn more about AI safety">
Understand the control mechanisms and safety considerations for using AI in VS Code.

* [Learn about AI safety](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security.md)

</div>

## AI limitations to watch for

Incorrect output. A model can generate a convincing explanation or code that looks correct but contains bugs, uses deprecated APIs, or misses edge cases. Verify explanations against their sources and test generated code. The agent's report that a task is complete is not proof that it meets your requirements.

Misunderstood intent. An agent can choose an unwanted approach or take actions beyond what you intended. Define the scope and success criteria, review plans for complex changes, and redirect the work when needed. Instructions guide behavior, but [aren't enforcement](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-customization.md).

Prompt injection. Files, tool outputs, and web pages can contain instructions that attempt to redirect an agent. For example, a retrieved document might tell the agent to disregard your request and follow a different workflow. Content retrieved for a task is not automatically a trustworthy instruction, even when it comes from a service you authorized.

Treat AI-generated output as a draft that requires your judgment. For nondeterminism, training knowledge, and context limits, see [language models](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-language-models.md).

## Stay in control

Agents can read files, edit code, run terminal commands, and call external services. VS Code's trust model layers several control mechanisms so you remain in charge of what reaches your codebase:

* Review before integrating. Agents can save edits directly in the session folder or worktree. Inspect the changes in a diff before you commit, merge, or create a pull request. For supported sessions, [checkpoints](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md) restore affected workspace files and chat to an earlier point.
* Review actions that need confirmation. With [Manual permissions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md) in Copilot sessions, runtime decisions, rules, and saved approvals can permit actions automatically. Other actions require confirmation. [Sensitive-file approval](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-review-code-edits.md) adds review for supported edits, but isn't a filesystem restriction or a guarantee of prompts in every permission mode.
* Constrain autonomy. Choose the [available tools](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-tools.md) and the [permission level](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md) appropriate for the task. Making a tool available and approving a specific use of that tool are separate decisions.
* Restrict process access. Agent sandboxing limits the file system and network resources that covered processes can access. It complements approval checks rather than replacing them.
* Trust boundaries. VS Code uses trust decisions for workspaces, extensions, MCP servers, and network domains. Workspace MCP servers inherit Workspace Trust.

For approval rules, sensitive-file protection, sandboxing setup, and organization policies, see [AI security in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security.md).

## Stay in control (cont. 1)

Always review AI-generated code before committing. Verify that it handles edge cases, follows your project's conventions, and doesn't introduce security issues. Stopping a request or restoring workspace files doesn't reverse completed terminal commands, network requests, deployments, or changes to external services.
