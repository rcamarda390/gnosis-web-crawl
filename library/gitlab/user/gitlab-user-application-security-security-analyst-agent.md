---
title: "Security Analyst Agent"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/application_security/security_analyst_agent
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Security Analyst Agent."
relates_to:
  - by-subject/gitlab/user/gitlab-user-application-security-security-analyst-agent-2.md
---

# Security Analyst Agent

> Source: https://docs.gitlab.com/user/application_security/security_analyst_agent · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security Analyst Agent.

- Tier: Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated, GitLab Dedicated for Government

- [Introduced](https://gitlab.com/groups/gitlab-org/-/epics/19659) in GitLab 18.6.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/work_items/585273) in GitLab 18.8.

The Security Analyst Agent is a specialized AI assistant that helps with vulnerability management
and security analysis workflows in GitLab. It combines security expertise with deep knowledge of GitLab
security features, vulnerability reports, security dashboards, and compliance tools to help you
efficiently triage, assess, and remediate security findings.

Use the Security Analyst Agent when you need assistance with:

- Vulnerability triage: Analyze and prioritize security findings across different scan types.
- Risk assessment: Evaluate the severity, exploitability, and business impact of vulnerabilities.
- False positive identification: Distinguish genuine threats from benign findings.
- Compliance management: Understand regulatory requirements and remediation timelines.
- Security reporting: Generate summaries of security posture and remediation progress.
- Remediation planning: Create actionable plans to address security vulnerabilities.
- Security workflow automation: Streamline repetitive security assessment tasks.

The Security Analyst Agent understands GitLab-specific security implementations, including
vulnerability states, severity levels, and security scanner outputs. It can interpret EPSS scores,
CVE data, and reachability analysis to provide contextual security guidance.

<i class="fa-youtube-play" aria-hidden="true"></i>
For an overview, see [How to Use the GitLab Security Analyst Agent for AI-Powered Triage](https://www.youtube.com/watch?v=XqVmrsa9BnM).

## Use the Security Analyst Agent

You can use the Security Analyst Agent in the GitLab UI, VS Code, and JetBrains IDEs.

## In the GitLab UI

Prerequisites:

- Use a GitLab project with security scanning enabled.
- [Turn on](https://docs.gitlab.com/user/duo_agent_platform/agents/foundational_agents/_index.md#turn-foundational-agents-on-or-off) foundational agents.

To use the Security Analyst Agent in the GitLab UI:

1. In the top bar, select Search or go to and find your project.
1. On the GitLab Duo sidebar, select Add new chat .
1. From the dropdown list, select Security Analyst.

   A Chat conversation opens in the GitLab Duo sidebar on the right side of your screen.
1. Enter your security-related question or request. To get the best results from your request:

   - Provide context about your security requirements and risk tolerance.
   - Specify which types of vulnerabilities or scan results you're focusing on.
   - Include relevant project or component details when asking for analysis.
   - Ask for clarification if the Security Analyst Agent's recommendations do not align with your security policies.
   - Use specific vulnerability IDs or URLs when discussing particular findings.
