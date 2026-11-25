---
title: "Security threats in agentic systems"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/security_threats
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Security threats in agentic systems."
relates_to:
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-security-threats-2.md
---

# Security threats in agentic systems

> Source: https://docs.gitlab.com/user/duo_agent_platform/security_threats · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security threats in agentic systems.

Common security threats can affect agentic systems.
To improve your security posture, familiarize yourself with these threats and follow security
best practices when deploying and using agents and flows.

GitLab mitigates risks through built-in safeguards and security controls with the following mechanisms:

- [Composite identity](by-subject/gitlab/user/gitlab-user-duo-agent-platform-composite-identity.md) to [limit GitLab Duo Agent Platform access](https://docs.gitlab.com/editor_extensions/software_development.md#apis-that-the-flow-has-access-to), [improve the auditability of AI workflows](https://docs.gitlab.com/editor_extensions/software_development.md#audit-log), and even [attribute resources created by long-lived remote workflows to dedicate the agent's service account](https://docs.gitlab.com/development/ai_features/composite_identity.md#attributing-actions-to-the-correct-actor).
- [Remote execution environment sandbox](https://docs.gitlab.com/user/duo_agent_platform/environment_sandbox.md).
- Integrated [Visual Studio Code Dev Container](https://docs.gitlab.com/editor_extensions/visual_studio_code/setup.md#install-in-a-visual-studio-code-dev-container) sandbox.
- [Tools output sanitization](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/blob/main/duo_workflow_service/security/TOOL_RESPONSE_SECURITY.md).
- [Human in the loop approvals for chat-based GitLab Duo Agent Platform sessions](https://handbook.gitlab.com/handbook/engineering/architecture/design-documents/duo_workflow/#workflow-agents-tools).
- Integrated prompt injection detection tools such
  as [HiddenLayer](https://about.gitlab.com/privacy/subprocessors/#third-party-sub-processors).

## Prompt injection

Prompt injection is an attack where malicious instructions hidden in data cause an AI agent to
follow unintended commands instead of its original instructions.

## Common attack vectors

- File contents: Malicious code or instructions are hidden in files an agent reads.
- User input: Attackers embed commands in issues, comments, or merge request descriptions.
- External data: Repositories, APIs, or third-party data sources are compromised with malicious inputs.
- Tool outputs: Untrusted data is returned from external tools, services, or MCP servers.

## Potential impact

- Unauthorized actions: An agent can execute unintended operations like creating, modifying, or deleting resources.
- Data exposure: Sensitive information can be extracted or leaked.
- Privilege escalation: The agent might perform actions beyond its intended scope.
- Supply chain risks: Compromised agents can inject malicious code into repositories or deployments.

## The lethal trifecta

The [lethal trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) describes the three elements that make prompt injection attacks most dangerous:

- Access to sensitive systems: An agent can read private data (GitLab projects, files, credentials) or modify external systems (local environment, remote systems, GitLab entities).
- Exposure to untrusted content: Malicious instructions reach the agent through user-controlled sources such as issue and merge request descriptions, code comments, or file contents.
- Autonomous action without approval: The agent takes actions without human review or approval, including exfiltrating data through external communication or damaging external systems on the GitLab instance (deleting issues, merge requests, spamming comments).

#### Risk factors and impact

The following table shows strengths and risk factors for each GitLab Duo Agent Platform execution environment.
The table assumes agents and flows have access to all available tools.
