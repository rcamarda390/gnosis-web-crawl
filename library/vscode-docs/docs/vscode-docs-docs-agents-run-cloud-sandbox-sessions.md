---
title: "Run agent sessions in the cloud"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/cloud-sandbox-sessions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Run agent sessions in the cloud."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-cloud-sandbox-sessions-2.md
---

# Run agent sessions in the cloud

> Source: https://code.visualstudio.com/docs/agents/run/cloud-sandbox-sessions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Run agent sessions in the cloud.

A cloud session runs an agent in a managed execution environment, so you can work with it without keeping your development machine online. Start a task, send follow-up instructions, and reconnect to the existing session from VS Code. Your code and tools run in the cloud environment rather than on the device displaying the conversation.

Cloud sessions support continuity by separating the session's execution from your current client.

{% action-card title="Try a cloud agent session" display="inline" %}
Explore your own private repository in a cloud session, then continue the same conversation from a regular terminal.

* [Start in VS Code, continue in Copilot CLI](by-subject/vscode-docs/docs/vscode-docs-docs-agents-cloud-continuity-tutorial.md)

{% /action-card %}

## Choose cloud or your own machine

| Option | Choose it when |
|--------|----------------|
| Cloud session | You want to keep agent tools and changes off your local machine, or work on managed cloud compute without maintaining a host or keeping your own machine online. Reconnect to the existing session to continue the task. |
| [GitHub environments](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md) feature(github-environments) | You want to access sessions on your existing development machine across supported Copilot clients. That machine and its Agent Host must remain running. |
| [SSH or dev tunnels](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md) | You want VS Code-specific access to an agent host on another machine. |

Cloud execution separates agent activity from your local machine, but the agent can still affect the cloud workspace and services it has permission to access. See [cloud session security considerations](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-security.md).

A cloud session currently supports the Copilot harness only. You can choose an available model, but not switch to the Claude or Codex harness within the cloud session.

## Prerequisites

* Sign in with the GitHub account that has access to the cloud service and the repository you want to use. Availability depends on your account and organization.
* Turn on the setting(chat.agentHost.cloudSandbox.enabled) setting to create and discover cloud sessions. In the Agents window, this replaces the Copilot cloud agent workflow on GitHub Actions for new Cloud sessions.
* For the repository workflow below, choose a repository hosted on GitHub.com that your account can access.

To prevent this client from connecting to remote agent hosts, including those for cloud sessions, turn off setting(chat.remoteAgentHostsEnabled).

## Start a cloud session

You can start a cloud session from either the Agents window or the Chat view, with cloud session support enabled.

{% tabs id="chat-surface" %}
{% tab label="Agents window" %}

In the [Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md):

1. Select New to start a session.

1. Choose the Cloud environment, then use Choose Repository... to select the repository for the task.

1. Select an available model and review the session's available mode and permission controls.

1. Enter the task and its verification criteria, then send the prompt.

1. Wait for the cloud environment to connect and the repository to be ready. Continue in the session when the agent starts responding.

{% /tab %}
{% tab label="Chat view" %}

In the [Chat view](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-chat-view.md):

1. Create a new chat.

1. Open the Session Target control and select the Cloud option.

1. Review the repository for the task. A single GitHub repository in the current workspace is selected automatically. If the workspace has multiple GitHub repositories, choose one in the Repository picker. If no workspace repository is available, use Select repository... to search GitHub, or leave it unchanged to start a cloud session without a repository.

1. Select an available model and review the session's available mode and permission controls.

1. Enter the task and its verification criteria, then send the prompt.

1. Wait for the cloud environment and any selected repository to be ready. Continue in the session when the agent starts responding.

{% /tab %}
{% /tabs %}
