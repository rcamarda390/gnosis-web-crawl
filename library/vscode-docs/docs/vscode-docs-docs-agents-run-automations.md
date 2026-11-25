---
title: "Create and manage agent automations"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/automations.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Create and manage agent automations."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-automations-2.md
---

# Create and manage agent automations

> Source: https://code.visualstudio.com/docs/agents/run/automations.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Create and manage agent automations.

Automations run agent tasks from a saved prompt and session configuration. Use them for work such as summarizing repository changes or triaging issues without starting each session manually. Run an automation on demand, on a recurring schedule, or, for cloud automations, in response to supported repository events. You can ask an agent to create an automation, start from a template, or share an automation as a reusable file.

Run an automation locally when the task needs your development environment. Run it in GitHub's cloud feature(cloud-automations) when you want recurring repository work to continue while VS Code and your computer are off.

This article explains how to choose between local and cloud automations, and how to create, monitor, and safely manage them.

For a one-time request in a new session or an existing conversation, use [Send Later](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md) feature(agents-window-send-later).

## Prerequisites

* Set up and open the [Agents window](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md) with an available agent.
* For cloud automations feature(cloud-automations), sign in with a GitHub.com account that has write access to an eligible private repository. Your Copilot plan and organization must allow automations. See [GitHub automation availability and permissions](https://docs.github.com/en/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/about-automations#availability-and-permissions).

Automations and cloud automation management are on by default. If Automations isn't visible in the sidebar, check that setting(chat.automations.enabled) is on. If Run in the Cloud isn't available in the creation form, also check setting(chat.automations.cloud.enabled). Turning on these settings doesn't grant access to the GitHub service.

## Choose where an automation runs

You can choose to run an automation locally or in the cloud based on your needs:

| Option | Choose it when | Execution requirements |
|--------|----------------|------------------------|
| Local | The task needs your local workspace, tools, or development environment. | Keep your computer awake and the agent available for scheduled runs. |
| Cloud | You want unattended repository work on a schedule or in response to supported issue and pull request events. | Runs on GitHub, even when your computer is off. Requires an eligible repository and service access. |

GitHub service plans, permissions, billing, security, and supported triggers can change independently of VS Code. Review [GitHub Copilot automations](https://docs.github.com/en/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/about-automations) before enabling unattended cloud runs.

Automations start a run when a trigger fires. They are different from [cloud sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-cloud-sandbox-sessions.md), where you start an interactive task and reopen the same session to continue it. Creating a cloud session doesn't create an automation or schedule.
