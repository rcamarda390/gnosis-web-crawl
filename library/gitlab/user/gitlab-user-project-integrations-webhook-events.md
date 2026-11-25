---
title: "Webhook events"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/webhook_events
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Webhook events."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events-2.md
---

# Webhook events

> Source: https://docs.gitlab.com/user/project/integrations/webhook_events · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Webhook events.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

- Timestamp format in payloads [changed](https://gitlab.com/gitlab-org/gitlab/-/work_items/622832) from YYYY-MM-DD HH:MM:SS with a time zone (2016-08-12 15:23:28 UTC) to ISO 8601 with millisecond precision and a time zone designator (2016-08-12T15:23:28.000Z) in GitLab 19.0.

Connect GitLab to your external applications and automate your workflow with webhooks.
When specific events occur in GitLab, webhooks send HTTP POST requests with detailed
information to your configured endpoints.
Build automated processes that react to code changes, deployments, comments,
and other activities without manual intervention.

This page lists the events that are triggered for [project webhooks](by-subject/gitlab/user/gitlab-user-project-integrations-webhooks.md) and [group webhooks](by-subject/gitlab/user/gitlab-user-project-integrations-webhooks.md).

For a list of events triggered for system webhooks, see [system webhooks](https://docs.gitlab.com/administration/system_hooks.md).

## Events triggered for both project and group webhooks

| Event type                                                                    | Trigger |
|-------------------------------------------------------------------------------|---------|
| Comment event                                              | A new comment is made or edited on commits, merge requests, issues, and code snippets. |
| Deployment event                                        | A deployment starts, finishes, fails, is canceled, is awaiting approval, or is awaiting manual action. On Premium and Ultimate, also when a deployment is approved or rejected. |
| Emoji event                                                  | An emoji reaction is added or removed. |
| Feature flag event                                    | A feature flag is turned on or off. |
| GitLab Duo flow event                              | A GitLab Duo flow that references the webhook starts, finishes, or fails. |
| Job event                                                      | A job status changes. |
| Merge request event                                  | A merge request is created, edited, merged, or closed, or a commit is added in the source branch. |
| Milestone event                                          | A milestone is created, closed, reopened, or deleted. |
| Pipeline event                                            | A pipeline status changes. |
| Project or group access token event | A project or group access token will expire in 7, 30, or 60 days. |
| Push event                                                    | A push is made to the repository. |
| Release event                                              | A release is created, edited, or deleted. |

## Events triggered for both project and group webhooks (cont. 1)

| Event type                                                                    | Trigger |
|-------------------------------------------------------------------------------|---------|
| Tag event                                                      | Tags are created or deleted in the repository. |
| Vulnerability event                                  | A vulnerability is created or updated. |
| Wiki page event                                          | A wiki page is created, edited, or deleted. |
| Work item event                                          | A new work item is created or an existing one is edited, closed, or reopened. |
