---
title: "Composite identity: Composite identity workflow"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/composite_identity
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Composite identity: Composite identity workflow."
relates_to: ["gitlab-user-duo-agent-platform-composite-identity"]
---

# Composite identity

> Source: https://docs.gitlab.com/user/duo_agent_platform/composite_identity · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Composite identity: Composite identity workflow.

## Composite identity workflow

The composite identity is part of the workflow.

1. Create a flow in the AI Catalog.
   - No composite identity-related changes occur.
1. Enable the flow for a project.
   - A service account is created in the top-level group. (The name is similar to `ai-flowname-groupname`.)
   - The service account is added to the project with the Developer role.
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

## Token permissions for AI Catalog flows

AI Catalog flows use different token types with different permission scopes:

- OAuth tokens used for composite identity in AI workflows have access restricted to the `ai_workflows` and `mcp` scopes.
  This OAuth token is passed to the AI Gateway to run the flow.
- CI job tokens that are triggered as part of the flow have permissions further restricted by the
  [available job token permissions](../../ci/jobs/ci_job_token.md#job-token-access).

Because these are different token types with different scopes, the CI/CD job has different permissions than the OAuth token.

## Compliance considerations for merge requests

When a flow creates a merge request, the merge request is attributed to the human user who triggered the flow instead of the service account. This is done to adhere to compliance frameworks that require segregation of duties, including:

- SOC 2 (System and Organization Controls 2)
- SOX (Sarbanes-Oxley Act)
- ISO 27001 (Information Security Management)
- FedRAMP (Federal Risk and Authorization Management Program)

These frameworks typically require that a user cannot author code changes and approve those changes for production deployment.

### Understanding the attribution model

Even though the service account creates the commits and opens the merge request, the human user
is considered the author because:

- The human user directed the service account to create the changes.
- From a compliance perspective, prompting an AI system to write code is equivalent to writing the code yourself.
- The service account acts as a proxy for the human user's intent.
