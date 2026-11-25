---
title: "Composite identity: Data access"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/composite_identity
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Composite identity: Data access."
relates_to:
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-composite-identity.md
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-composite-identity-2.md
---

# Composite identity

> Source: https://docs.gitlab.com/user/duo_agent_platform/composite_identity · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Composite identity: Data access.

## Data access

Data access shows which requests the composite identity made during a session.

- Review the api_request_access_with_scope audit events.
  These events record the method and path of REST API requests made with the ai_workflows token scope.
  These events cover REST API requests only, not GraphQL requests or Git operations like cloning the repository.
  These events are user-scoped, so they appear in
  [instance audit events](https://docs.gitlab.com/administration/compliance/audit_event_reports.md#instance-audit-events),
  not group or project audit events.
- Review the [AI audit events](https://docs.gitlab.com/user/ai-governance/ai-audit-events.md).
  These events are available only if AI audit event storage was turned on before the session ran.
- Search the API logs for entries that include a meta.scoped_user field.
  This field is present only for requests made with a composite identity,
  and contains the user the session is attributed to.
  - On GitLab Self-Managed, search [api_json.log](https://docs.gitlab.com/administration/logs/_index.md#api_jsonlog).
  - On GitLab Dedicated, search the [application logs](https://docs.gitlab.com/administration/dedicated/monitor.md) in your Amazon S3 bucket.

## Token permissions for AI Catalog flows

AI Catalog flows use different token types with different permission scopes:

- OAuth tokens used for composite identity in AI workflows have access restricted to the ai_workflows and mcp scopes.
  This OAuth token is passed to the AI Gateway to run the flow.
- CI job tokens that are triggered as part of the flow have permissions further restricted by the
  [available job token permissions](https://docs.gitlab.com/ci/jobs/ci_job_token.md#job-token-access).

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

This attribution applies to authorship only. It does not determine [who is billed for usage](https://docs.gitlab.com/subscriptions/gitlab_credits.md#billing-subjects-for-credit-usage).
