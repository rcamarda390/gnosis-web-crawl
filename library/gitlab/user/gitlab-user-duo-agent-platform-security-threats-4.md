---
title: "Security threats in agentic systems: Mitigation"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/security_threats
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Security threats in agentic systems: Mitigation."
relates_to:
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-security-threats.md
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-security-threats-3.md
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-security-threats-5.md
---

# Security threats in agentic systems

> Source: https://docs.gitlab.com/user/duo_agent_platform/security_threats · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security threats in agentic systems: Mitigation.

## Mitigation

Apply the principle of least privilege to agents, just as you would for human team members.
Give agents only the permissions and tools they need for their specific tasks.

#### Turn off GitLab Duo

To prevent GitLab Duo from accessing resources on a specific group or project, you can [turn off flow execution](https://docs.gitlab.com/user/duo_agent_platform/flows/foundational_flows/_index.md#turn-foundational-flows-on-or-off).

#### Scope agents to specific tasks

Design agents with a narrow, well-defined purpose.
For example, a code review agent should focus on reviewing code and related work items.
It should not need access to [tools](https://handbook.gitlab.com/handbook/engineering/architecture/design-documents/duo_workflow/#workflow-agents-tools) like run_command to be effective.
Limiting tool access reduces the attack surface and prevents attackers from abusing unnecessary capabilities.

Scoping agents to specific tasks also improves LLM output quality by keeping the agent focused on its core responsibility.

#### Use detailed and prescriptive prompts

Write clear, detailed system prompts that define the following operational boundaries:

- The agent's role and responsibilities.
- What actions the agent is allowed to take.
- What data sources the agent can access.

#### Detect prompt injection attempts

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/584290) in GitLab 18.8 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named ai_prompt_scanning. Enabled on GitLab.com.

> [!flag]
> The availability of this feature is controlled by a feature flag.
> For more information, see the history.

Prerequisites:

- You must be using the GitLab AI Gateway.
- You must have the Owner role for the group.

To configure prompt injection protection:

## Mitigation (cont. 1)

1. In the top bar, select Search or go to and find your group.
1. In the left sidebar, select Settings > General.
1. Expand GitLab Duo features.
1. Under Prompt injection protection, select an option:
   - No checks: Turn off scanning entirely. No prompt data is sent to third-party services.
   - Log only: Scan and log results, but do not block requests. On GitLab.com, this is the default.
   - Interrupt: Scan and block detected prompt injection attempts.
1. Select Save changes.

#### Avoid the lethal trifecta through careful tool selection

Reduce the impact of prompt injection attacks by carefully selecting which tools an agent can access.
The goal is to break one of the three conditions of the lethal trifecta.

##### Example: Restrict write access to local environment

Allow an agent to read from many resources, but restrict write access to the local user environment.
This creates a review opportunity: users can examine the agent's output before it's posted publicly and detect attempts to exfiltrate sensitive information.

##### Example: Restrict read access to controlled environment

Allow an agent to write to many resources, but restrict read access to a controlled environment.
For example, limit the agent to read only from a local file system subtree opened in an IDE.
This prevents the agent from accessing public repositories where attackers could inject malicious prompts.
Because the agent only reads from trusted, private sources, attackers cannot inject instructions through public merge requests or public issues.
This breaks the "exposure to untrusted content" condition of the lethal trifecta.

#### Use VS Code Dev Containers when running GitLab Duo in the IDE

Review the [security considerations for editor extensions](https://docs.gitlab.com/editor_extensions/security_considerations.md).
