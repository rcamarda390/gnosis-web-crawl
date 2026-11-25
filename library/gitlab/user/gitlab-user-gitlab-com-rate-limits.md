---
title: "GitLab.com rate limits"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_com/rate_limits
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab.com rate limits."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-com-rate-limits-2.md
---

# GitLab.com rate limits

> Source: https://docs.gitlab.com/user/gitlab_com/rate_limits · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab.com rate limits.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com

The following rate limits apply to GitLab.com.

GitLab Self-Managed and GitLab Dedicated instances have their own limits, which the operator
of the instance controls. If you do not use GitLab.com, see
[rate limits](https://docs.gitlab.com/rate_limits/_index.md) or
[authenticated user rate limits](https://docs.gitlab.com/administration/dedicated/user_rate_limits.md) instead.

## Rate limits by plan

> [!note]
> The limits in this section are proposed and are not in effect yet. The limits in
> current rate limits apply today and continue to apply after these
> changes take effect. GitLab announces specific dates in advance. Before a limit is enforced,
> GitLab runs scheduled brownout windows, when the new limit is briefly active so you can see how
> the new limit affects your workloads.

Rate limits are becoming tier-aware. Instead of a single number for everyone, limits reflect your
plan and apply for each user and for each top-level group. Authenticated requests receive your
plan's full allowance. Anonymous requests receive a much lower allowance, in line with similar
platforms.

Each plan has two limits for authenticated traffic, and the sustained limit takes precedence:

- A sustained limit, measured each hour. Use this number to plan your usage.
- A burst limit, measured each minute. GitLab sets this default so a short spike does not consume
  an entire hourly allowance at once.

For steady work, you reach the sustained limit first. Sending requests at the burst limit for a
full hour would exceed the sustained limit on every plan. Treat the burst limit as a ceiling for
short spikes, not a rate you can maintain.

Requests at the burst limit reach the sustained limit in approximately 50 minutes in Free,
12 minutes in Premium, and 12.5 minutes in Ultimate.

These limits apply to API requests, web requests, and authenticated Git over HTTPS requests.
Each Git clone, fetch, or push counts as one request, and so does each Git LFS transfer.
Some unauthenticated requests do not count against the unauthenticated limit of 60 requests
each hour from an IP address:

## Rate limits by plan (cont. 1)

- Git over HTTPS requests
- Requests to the home page (/)
- Sign-in requests, including [SAML SSO](https://docs.gitlab.com/user/group/saml_sso/_index.md) and sign-in with a
  third-party provider such as Google or GitHub
- Sign-up requests, including username availability checks and identity verification
- Requests to reset a password, confirm an email address, or unlock an account
- Free trial sign-up requests
- Container image requests to the [dependency proxy](https://docs.gitlab.com/user/packages/dependency_proxy/_index.md)
- [OAuth 2.0](https://docs.gitlab.com/api/oauth2.md) authorization, access token, device authorization, and dynamic client
  registration requests
- [OpenID Connect](https://docs.gitlab.com/integration/openid_connect_provider.md) discovery requests, such as the ones
  cloud providers make to verify [CI/CD ID tokens](https://docs.gitlab.com/ci/secrets/id_token_authentication.md)
- OAuth discovery requests that [MCP clients](by-subject/gitlab/user/gitlab-user-model-context-protocol-mcp-server.md) make before they sign in
- Terraform service discovery requests, made before installing modules from the
  [Terraform module registry](https://docs.gitlab.com/user/packages/terraform_module_registry/_index.md)
- [Feature flag](https://docs.gitlab.com/operations/feature_flags.md) polling from Unleash clients
- Requests that register a runner with a registration token
- [SCIM](https://docs.gitlab.com/user/group/saml_sso/scim_setup.md) provisioning requests from an identity provider
- Requests that Jira Cloud sends to the [GitLab for Jira Cloud app](https://docs.gitlab.com/integration/jira/connect-app.md),
  such as searching for and linking repositories
- Create-branch links from Jira that GitLab.com
  [redirects to a GitLab Self-Managed or GitLab Dedicated instance](https://docs.gitlab.com/administration/settings/jira_cloud_app.md#gitlabcom-handling-of-branch-creation)
- Requests from the [GitLab for Slack app](by-subject/gitlab/user/gitlab-user-project-integrations-gitlab-slack-application.md)
- Requests that [trigger a pipeline with a pipeline trigger token](https://docs.gitlab.com/ci/triggers/_index.md)
- [Alerts](https://docs.gitlab.com/operations/incident_management/integrations.md) that monitoring tools send to an
  alert integration endpoint
