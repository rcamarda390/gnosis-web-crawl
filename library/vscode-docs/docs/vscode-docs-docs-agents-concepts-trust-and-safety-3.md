---
title: "Understand trust and safety for AI agents: Agent sandboxing"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/concepts/trust-and-safety.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Understand trust and safety for AI agents: Agent sandboxing."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-trust-and-safety.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-trust-and-safety-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-trust-and-safety-4.md
---

# Understand trust and safety for AI agents

> Source: https://code.visualstudio.com/docs/agents/concepts/trust-and-safety.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Understand trust and safety for AI agents: Agent sandboxing.

## Agent sandboxing

Agent sandboxing uses operating system-level isolation to restrict what terminal commands can access on the machine where they run. Instead of relying solely on approval prompts before each action, sandboxing enforces configured file system and network boundaries.

In Copilot sessions that use the default tools, sandboxing covers shell execution and child processes. It can also cover MCP and language servers started or managed for the session when configured. Built-in and other non-process tools remain outside this process sandbox and use separate permission checks.

Sandboxing and approval answer different questions:

| Control | Question it answers |
|---------|---------------------|
| Approval | Can this action run without asking for confirmation? |
| Sandboxing | Which resources can this covered process access when it runs? |

Turning on sandboxing doesn't block outbound network access by default. Configure network access separately. For prerequisites, default behavior, and harness differences, see [configure agent sandboxing](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md).

## Why sandboxing matters

Approval checks can pause a tool call for review, while runtime decisions and saved approvals can let other calls run automatically. Relying on approval decisions alone has practical limits:

* Approval fatigue. Repeatedly approving commands can cause you to pay less attention to what you're approving, especially during long agent sessions.

* Parsing limitations. Auto-approval rules use best-effort command parsing. A command matching a rule isn't proof that its effects are safe.

* Prompt injection. Malicious content in files, tool outputs, or web pages can attempt to trick the agent into running harmful commands. If you approve without careful review, it might result in unintended actions and security risks.

* Unintended actions on external services. Even without malicious intent, an agent with network access can perform actions on your behalf that are difficult to reverse. For example, the agent might provision cloud resources, modify infrastructure settings, push code to a remote repository, or call an API that triggers a deployment or a financial transaction. Blocking outbound connections, or limiting them to required domains where domain filtering is supported, reduces this risk for sandboxed commands.

Sandbox restrictions apply to covered processes even when their actions are auto-approved. If an action needs access outside the sandbox, review that request rather than treating broader access as a routine way to make the task succeed.

## How sandboxing works

Sandboxing enforces two types of isolation:

* File system isolation limits read and write access to configured paths. It protects sensitive locations, such as SSH keys and shell configuration, and applies to child processes such as package managers and build scripts.
* Network isolation blocks outbound connections or, where supported, limits them to configured domains. Domain-filtering capabilities vary by terminal implementation and platform.

Terminal and child-process restrictions use operating system protections. Other supported operations can use checks inside the process that runs the agent. The implementation and supported restrictions depend on the platform and harness. Check the [platform prerequisites](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md) on the machine where commands run.
