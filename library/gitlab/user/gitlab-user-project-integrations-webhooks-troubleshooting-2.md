---
title: "Troubleshooting webhooks: Error: Webhook rate limit exceeded"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/webhooks_troubleshooting
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-12"
task: "Use Troubleshooting webhooks: Error: Webhook rate limit exceeded."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhooks-troubleshooting.md
---

# Troubleshooting webhooks

> Source: https://docs.gitlab.com/user/project/integrations/webhooks_troubleshooting · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting webhooks: Error: Webhook rate limit exceeded.

## Error: Webhook rate limit exceeded

A webhook might fail because of rate limiting.
GitLab.com limits the total number of webhook calls each minute for each top-level namespace.
For more information, see [rate limits](by-subject/gitlab/user/gitlab-user-gitlab-com.md).

To confirm if rate limiting is the issue:

1. Check your GitLab logs for the message Webhook rate limit exceeded.
1. Reduce the number of events that trigger webhooks or
   contact GitLab Support to discuss your rate limit requirements.

## Custom webhook template with unquoted placeholders cannot be saved

In GitLab 18.8 through 18.10, [custom webhook templates](by-subject/gitlab/user/gitlab-user-project-integrations-webhooks.md)
with unquoted payload fields cannot be saved. This issue was resolved in GitLab 18.11.
As a workaround, wrap fields in quotes, or upgrade to GitLab 18.11 or later. For example,
{"value": {{id}}} would become {"value": "{{id}}"}.

Quoted fields produce string values instead of numeric values. If this is
incompatible with your webhook and you need to make changes to it, upgrading
is recommended.

## Duplicate deployment failure alerts after a rejection

When a deployment to a [protected environment](https://docs.gitlab.com/ci/environments/deployment_approvals.md)
is rejected, GitLab sends a status: "rejected" webhook, followed by a
status: "failed" webhook for the same deployment_id when the deployment
job is dropped. The failed event is the existing lifecycle event and does
not include approval fields, so a receiver that alerts on status: "failed"
might raise a duplicate alert for a deployment that was intentionally rejected.

To avoid duplicate alerts:

1. Correlate events by deployment_id and treat a status: "failed" event
   that follows a status: "rejected" event for the same deployment as the
   same event.
1. To distinguish rejection-driven failures from genuine failures, listen for
   the status: "rejected" event and store the deployment IDs that were
   rejected. When a status: "failed" event arrives, suppress the alert if
   its deployment_id is in that set.
