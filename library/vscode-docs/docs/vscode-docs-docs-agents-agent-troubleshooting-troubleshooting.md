---
title: "Troubleshoot AI in Visual Studio Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/agent-troubleshooting/troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Troubleshoot AI in Visual Studio Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-troubleshooting-2.md
---

# Troubleshoot AI in Visual Studio Code

> Source: https://code.visualstudio.com/docs/agents/agent-troubleshooting/troubleshooting.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshoot AI in Visual Studio Code.

When chat, agents, or inline suggestions do not behave as expected, start with the symptom you see. This article helps you choose the right diagnostic tool, interpret the result, and collect useful evidence if you need to report the issue.

## Choose a troubleshooting path

| Symptom | Start here | Next step |
|---------|------------|-----------|
| Chat or agents are unavailable | Check [chat and agent requirements](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-faq.md). | Confirm your account, plan, settings, and organization policies. |
| Inline suggestions do not appear | Check the [inline suggestion requirements](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-faq.md). | Inspect the Copilot logs if the requirements are met. |
| Copilot cannot connect or sign in | Collect network diagnostics. | Check your firewall, proxy, or VPN configuration. |
| A GitHub environment or its sessions are missing, offline, or disconnected | [Troubleshoot GitHub environments](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md). | Check feature availability, account, host sharing, connection status, and session filters. |
| A cloud session won't start or an existing cloud session is read-only | [Troubleshoot cloud sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-cloud-sandbox-sessions.md). | Check feature settings, service and repository access, and the environment's connection state. |
| A cloud automation is unavailable, won't run, or continues after controls are hidden | [Troubleshoot cloud automations](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-automations.md). | Check account and repository eligibility, trigger type, enabled state, and the automation's configuration on GitHub. |
| Instructions are ignored | Check customization diagnostics. | Inspect the session to verify which instructions reached the model. |
| A file, tool, or expected step is missing from a response | Inspect chat interactions. | Compare the session events with the request sent to the model. |

## Choose a troubleshooting path (cont. 1)

| Symptom | Start here | Next step |
|---------|------------|-----------|
| A response is slow or uses more tokens than expected | Open the Agent Debug Logs Summary view. | Use the Cache Explorer only if the session reports low cache reuse. |
| An MCP server or tool is unavailable | Troubleshoot MCP servers. | Inspect the server output and the tools available to the request. |
| Sandboxing reports missing dependencies, or sandboxed tools fail with certificate errors | [Troubleshoot agent sandboxing](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md). | Check dependencies, proxy access, and certificate trust on the agent host. |

## Start with basic checks

Before you collect detailed logs:

1. Run Code: Check for Updates from the Command Palette to update VS Code.
1. Confirm your access method. Sign in with the GitHub account that has your Copilot plan, or select a configured bring-your-own-key model for supported chat features. Some features require the GitHub Copilot service. For details, see [GitHub Copilot subscription questions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-faq.md).
1. Open the Copilot status dashboard in the Status Bar and check whether you have reached an allowance. A temporary rate limit is separate from your monthly allowance.
1. Check whether a workspace setting or organization policy turns off the affected feature. For agent availability, see [Agents are not available in chat](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-faq.md).
1. Reproduce the issue in a new chat session. When you compare two runs, keep the prompt, model, and available tools consistent.

For organization-managed restrictions, contact your administrator. Administrators investigating unexpected restrictions can follow [managed-installation troubleshooting](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-troubleshooting.md).
