---
title: "Composite identity"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/composite_identity
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Composite identity."
relates_to:
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-composite-identity-2.md
---

# Composite identity

> Source: https://docs.gitlab.com/user/duo_agent_platform/composite_identity · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Composite identity.

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/554156) in GitLab 18.3 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named duo_workflow_use_composite_identity, disabled by default.
- [Enabled by default](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/212618) in GitLab 18.6.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/work_items/585273) in GitLab 18.8.
- Composite identity automatically included in GitLab Duo Agent Platform and setting to turn composite identity on or off [removed](https://gitlab.com/gitlab-org/gitlab/-/work_items/588629) in GitLab 18.9.
- Feature flag duo_workflow_use_composite_identity [removed](https://gitlab.com/gitlab-org/gitlab/-/issues/554199) in GitLab 19.3.

Composite identity is an authentication and authorization mechanism that combines two identities into a single token:

- A service account. The agent that performs the actual actions.
- A human user. The person who initiated the request.

Service accounts have a composite identity because a human user initiates the actions they perform.
The exception is [scheduled automations](https://docs.gitlab.com/user/duo_agent_platform/automations/_index.md#scheduled-automations), which run with no human user.

Composite identity is automatically included in GitLab Duo Agent Platform.

This dual-identity approach solves a critical challenge:
agents need to act with access that does not exceed the access of the user who triggered them, or the access that the service account was granted,
while maintaining a distinct identity that clearly shows the action was
performed by an agent, not directly by the human user.

## Why composite identity matters

The composite identity is important because it helps ensure:

- Traceability: All agent activities are clearly attributed to a service account,
  making it easy to identify automated actions in audit logs and commit histories.
- Security: The agent can perform actions that only the service account and
  the triggering user have access to do. This intersectional access prevents privilege escalation.
- Accountability: The human user's identity is embedded in the token, creating an audit trail
  that links agent actions back to the person who initiated them.

For example, when you ask an agent to create tests for your code,
the resulting commits will show they were created by the service account on your behalf.

## Where composite identity is used

Composite identity is used when flows and agents execute on runners. This list includes:

- Foundational flows.
- Custom flows.
- External agents.
- Any flow started through the endpoint api/v4/ai/duo_workflows/workflows.

Composite identity does not apply to:

- GitLab Duo Agentic Chat in the UI and IDE.
- Flows that a scheduled automation runs. These flows run as a dedicated service account, and the role
  of that account is the only limit on what the flow can do. For more information, see
  [service account for scheduled automations](https://docs.gitlab.com/user/duo_agent_platform/automations/_index.md#service-account-for-scheduled-automations).

## How composite identity works

The token that authenticates requests is a composite of two identities:

- Primary author: The human user who started the agent or flow.
  The human user's id is included in the scopes of the token by using a [dynamic scope](https://github.com/doorkeeper-gem/doorkeeper/pull/1739).
- Secondary author: A [service account](https://docs.gitlab.com/user/profile/service_accounts.md),
  which is the owner of the token and has the Developer role.

This composite identity ensures that any activities authored by the GitLab Duo Agent Platform are
attributed to the human user, while preventing
[privilege escalation](https://en.wikipedia.org/wiki/Privilege_escalation) by either the human user or the service account.
