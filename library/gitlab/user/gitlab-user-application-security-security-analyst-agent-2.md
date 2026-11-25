---
title: "Security Analyst Agent: In VS Code"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/application_security/security_analyst_agent
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Security Analyst Agent: In VS Code."
relates_to:
  - by-subject/gitlab/user/gitlab-user-application-security-security-analyst-agent.md
  - by-subject/gitlab/user/gitlab-user-application-security-security-analyst-agent-3.md
---

# Security Analyst Agent

> Source: https://docs.gitlab.com/user/application_security/security_analyst_agent · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security Analyst Agent: In VS Code.

## In VS Code

Prerequisites:

- Use a GitLab project with security scanning enabled.
- [Turn on](https://docs.gitlab.com/user/duo_agent_platform/agents/foundational_agents/_index.md#turn-foundational-agents-on-or-off) foundational agents.
- Install and configure [GitLab for VS Code](https://docs.gitlab.com/editor_extensions/visual_studio_code/setup.md)
  version 6.57.3 or later.
- Set a [default GitLab Duo namespace](https://docs.gitlab.com/user/profile/preferences.md#set-a-default-gitlab-duo-namespace).

To use the Security Analyst Agent in VS Code:

1. In VS Code, in the Secondary Side Bar, select GitLab Duo.
1. Under the message box, from the agent dropdown list, select Security Analyst.
   In the [classic layout](by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat.md), select the Chat tab, then from the
   New chat dropdown list, select Security Analyst.
1. Enter your security-related question or request. To get the best results from your request:

   - Provide context about your security requirements and risk tolerance.
   - Specify which types of vulnerabilities or scan results you're focusing on.
   - Include relevant project or component details when asking for analysis.
   - Ask for clarification if the Security Analyst Agent's recommendations do not align with your security policies.
   - Use specific vulnerability IDs or URLs when discussing particular findings.

## In JetBrains IDEs

Prerequisites:

- Use a GitLab project with security scanning enabled.
- [Turn on](https://docs.gitlab.com/user/duo_agent_platform/agents/foundational_agents/_index.md#turn-foundational-agents-on-or-off) foundational agents.
- Install and configure the [GitLab Duo plugin for JetBrains IDEs](https://docs.gitlab.com/editor_extensions/jetbrains_ide/setup.md)
  version 3.11.1 or later.
- Set a [default GitLab Duo namespace](https://docs.gitlab.com/user/profile/preferences.md#set-a-default-gitlab-duo-namespace).

First, enable the GitLab Duo Agent Platform:

1. In your JetBrains IDE, go to Settings > Tools > GitLab Duo.
1. Under GitLab Duo Agent Platform, select the Enable GitLab Duo Agent Platform checkbox.
1. Restart your IDE if prompted.

Then, to use the Security Analyst Agent:

1. In your JetBrains IDE, on the right tool window bar, select GitLab Duo Agent Platform .
1. Under the message box, from the agent dropdown list, select Security Analyst.
   In the [classic layout](by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat.md), select the Chat tab, then from the
   New chat dropdown list, select Security Analyst.
1. Enter your security-related question or request. To get the best results from your request:

   - Provide context about your security requirements and risk tolerance.
   - Specify which types of vulnerabilities or scan results you're focusing on.
   - Include relevant project or component details when asking for analysis.
   - Ask for clarification if the Security Analyst Agent's recommendations do not align with your security policies.
   - Use specific vulnerability IDs or URLs when discussing particular findings.
