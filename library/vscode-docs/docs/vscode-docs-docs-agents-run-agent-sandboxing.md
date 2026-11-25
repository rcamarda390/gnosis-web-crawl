---
title: "Sandbox Copilot agent sessions"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/agent-sandboxing.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Sandbox Copilot agent sessions."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing-2.md
---

# Sandbox Copilot agent sessions

> Source: https://code.visualstudio.com/docs/agents/run/agent-sandboxing.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Sandbox Copilot agent sessions.

Agent sandboxing restricts which files terminal commands can read or change and which network destinations they can reach. The restrictions also apply to programs those commands start, such as build scripts and package managers.

This guide covers Copilot harness sessions in VS Code using the default shell on your machine or a connected remote machine. Use it to turn on and verify sandboxing, adjust file access, configure network access, or troubleshoot a blocked operation. The deprecated Local harness and the optional custom terminal tool have separate compatibility guidance.

## Sandboxing by harness

The Sandboxing for terminal toggle described in this guide applies to the Copilot harness. Turning it on doesn't configure sandboxing for Claude or Codex sessions.

| Harness | Sandbox controls |
|---|---|
| Copilot | Uses the session toggle and settings described below. Permission levels are separate: Allow all doesn't turn off an enabled sandbox. |
| Claude | Uses its own runtime configuration rather than the Copilot sandbox settings. Its [permission modes](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md) control tool approvals. Don't treat a permission mode as confirmation that commands are sandboxed. |
| Codex (direct integration, Experimental) | The [approval preset](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md) also controls sandboxing. Default Permissions and Auto-Review use the same sandbox with workspace write access. Full Access removes that sandbox's restrictions and skips approval prompts. |

Claude and Codex can't enforce Copilot's enterprise-managed sandbox settings. They are [disabled when those managed settings apply](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md) unless an administrator permits them. Permitting a harness doesn't make it enforce those settings.

## Understand the sandbox boundary

In Copilot sessions, [permissions and approvals](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md) determine whether an action can run without asking you. Sandboxing limits at the operating system level what it can access when it runs. Selecting Allow all or saving a command approval doesn't turn off the sandbox or make a read-only folder writable.

The sandbox covers terminal commands and their child processes. It can also cover MCP and language servers managed for the session. It doesn't cover every agent tool. Tools that don't start operating system processes have their own permission checks.

The working directory is writable by default, but it isn't the only location the sandbox can access. Common developer-tool directories and caches are also accessible by default. Use the effective policy report to see the restrictions for your specific session rather than assuming everything outside the workspace is blocked.

Sandboxed processes still run under your account on the execution machine. Sandboxing isn't a virtual machine, a user-account boundary, or a replacement for endpoint security. It is also different from running the session in a Dev Container or a [managed cloud environment](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-cloud-sandbox-sessions.md) feature(cloud-sessions). For the security model and limitations, see [Trust and safety](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-trust-and-safety.md).

> [!IMPORTANT]
> Turning on sandboxing doesn't block outbound network access by default. Configure network access separately if you need to restrict connections.

<a name="turn-on-sandboxing-on-the-execution-host"></a>
