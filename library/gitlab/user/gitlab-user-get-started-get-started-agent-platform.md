---
title: "Get started with the GitLab Duo Agent Platform"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/get_started/get_started_agent_platform
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Get started with the GitLab Duo Agent Platform."
relates_to:
  - by-subject/gitlab/user/gitlab-user-get-started-get-started-agent-platform-2.md
---

# Get started with the GitLab Duo Agent Platform

> Source: https://docs.gitlab.com/user/get_started/get_started_agent_platform · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Get started with the GitLab Duo Agent Platform.

The GitLab Duo Agent Platform is an AI-native solution that embeds multiple
intelligent assistants ("agents")
throughout the software development lifecycle.

- Instead of following a linear workflow, collaborate asynchronously with AI agents.
- Delegate routine tasks, from code refactoring and security scans to research,
  to specialized AI agents.

The Agent Platform is made up of several features,
which are available in the GitLab UI and IDEs.

## Step 1: Access GitLab Duo Chat

GitLab Duo Agentic Chat is your interface for asking questions and interacting with agents.
It can provide advice, but it can also propose and implement solutions.

Chat has access to your project, including issues, merge requests, commits,
and CI/CD pipelines, and Chat maintains context across conversations.
You can build up complexity gradually, reference previous responses, and iterate
until you reach the desired outcome.

GitLab Duo Chat is available in:

- The GitLab UI.
- A variety of IDEs.
- The GitLab Duo CLI.

For more information, see:

- [GitLab Duo Agentic Chat](by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat.md).
- [GitLab Duo CLI](by-subject/gitlab/user/gitlab-user-gitlab-duo-cli.md).

## Step 2: Work with agents

Agents are specialized AI assistants designed for specific workflows.

- Foundational agents are available by default and handle common development tasks.
  The GitLab Duo Agent provides general assistance for questions, explanations, and code navigation.
  Other foundational agents help with things like planning releases or securing code.
- Custom agents are created by your organization to address team-specific workflows.
  You can build agents for code review standards, compliance checks, deployment automation,
  or any workflow that's unique to your team.
- External agents integrate GitLab with AI model providers you already use.
  You trigger external agents from issues, epics, and merge requests.

For more information, see:

- [Agents overview](by-subject/gitlab/user/gitlab-user-duo-agent-platform-agents.md).
- [Foundational agents](https://docs.gitlab.com/user/duo_agent_platform/agents/foundational_agents/_index.md).
- [Custom agents](https://docs.gitlab.com/user/duo_agent_platform/agents/custom.md).
- [External agents](https://docs.gitlab.com/user/duo_agent_platform/agents/external.md).

## Step 3: Use multiple agents together in a flow

A flow is a combination of one or more agents working together to complete a task.
Flows can help you automate multi-step workflows that would typically require
manual coordination between tools or team members.

For example, you can trigger a flow from a merge request, and the flow can do
a security scan, review code, generate tests, and draft documentation.

GitLab provides foundational flows, like the software development flow in your IDE,
or flows in the UI that do things like converting or fixing CI/CD pipelines.
You can also create your own custom flows.

The AI Catalog is the central location where you discover and create agents and flows,
and enable them for use in your projects.

For more information, see:

- [Flows](by-subject/gitlab/user/gitlab-user-duo-agent-platform-flows.md).
- [AI Catalog](by-subject/gitlab/user/gitlab-user-duo-agent-platform-ai-catalog.md).
- [Automations](https://docs.gitlab.com/user/duo_agent_platform/automations/_index.md).

## Step 4: Monitor and review agent activity

Actions an agent takes are tracked in a session with logs.
Sessions can help aid with debugging, facilitate learning, and support audit requirements.

To view sessions, go to your project and select AI > Sessions.

For more information, see:

- [Sessions](by-subject/gitlab/user/gitlab-user-duo-agent-platform-sessions.md).
