---
title: "Composite identity: Composite identity workflow"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/composite_identity
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Composite identity: Composite identity workflow."
relates_to:
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-composite-identity.md
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-composite-identity-3.md
---

# Composite identity

> Source: https://docs.gitlab.com/user/duo_agent_platform/composite_identity · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Composite identity: Composite identity workflow.

## Composite identity workflow

The composite identity is part of the workflow.

1. Create a flow in the AI Catalog.
   - No composite identity-related changes occur.
1. Enable the flow for a project.
   - A service account is created in the top-level group.
     For custom flows, the username is similar to ai-<flow_name>-<top_level_group_name>.
     For foundational flows, the username is similar to duo-<flow_name>-<top_level_group_name>.
   - The service account is added to the project with the Developer role.
     A foundational flow service account is added to
     [each project that has foundational flows turned on](https://docs.gitlab.com/user/duo_agent_platform/flows/foundational_flows/_index.md#service-account-and-automation-setup).
1. A user executes the flow.
   - The flow is executed by a one-time composite identity.
     This identity has a combination of the user's role and the service account's Developer role,
     whichever is more restrictive. So if the user is a Maintainer,
     but the service account is a Developer, the Developer role is used.
   - The flow has access to all projects that both:
     - The user has access to.
     - The service account has been added to.

     For example, if the service account has been added to other projects,
     and the user has access to those projects,
     the flow can access those projects even if the user has not used the flow there before.

     Some users can access every project in a group, like administrators or
     users with the Owner role for the top-level group.
     For these users, the projects the service account is a member of set the limit on what the flow can access.

## Investigate activity by a service account

Service account membership, sessions, and data access are separate signals.
To investigate whether a service account accessed project data, collect evidence for each signal.

## Membership

Membership shows that the service account is authorized to access a project,
not that the service account accessed the project.

- To check the service account's membership, [view the project members](by-subject/gitlab/user/gitlab-user-project-members.md).
  Use the members list as the authoritative source, because not every foundational flow membership change creates an audit event.
- To check membership history, review the member_created, member_destroyed, and duo_service_account_provisioned
  [audit events](https://docs.gitlab.com/user/compliance/audit_event_types.md).
- To check when automations were created, changed, or deleted in a project, review the
  flow_trigger_created, flow_trigger_updated, and flow_trigger_deleted audit events.
  Like membership, these events show configuration changes, not flow runs.

## Session

A session shows that a flow used the service account, and which user the run is attributed to.

- Review the [sessions](by-subject/gitlab/user/gitlab-user-duo-agent-platform-sessions.md) for the project, including the user for each session.
  Sessions are deleted after the [session retention period](by-subject/gitlab/user/gitlab-user-duo-agent-platform-sessions.md).
- Review the CI/CD job logs for each session.
  The logs show the commands the flow ran on the runner, including repository checkout.
