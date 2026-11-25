---
title: "Webhooks: Auto-disabled webhooks"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/webhooks
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Webhooks: Auto-disabled webhooks."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhooks.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhooks-6.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhooks-8.md
---

# Webhooks

> Source: https://docs.gitlab.com/user/project/integrations/webhooks · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Webhooks: Auto-disabled webhooks.

## Auto-disabled webhooks

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/385902) for group webhooks in GitLab 15.10.
- [Disabled on GitLab Self-Managed](https://gitlab.com/gitlab-org/gitlab/-/issues/390157) for project webhooks in GitLab 15.10 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named auto_disabling_web_hooks.
- Fails to connect and Failing to connect [renamed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/166329) to Disabled and Temporarily disabled in GitLab 17.11.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/166329) to become permanently disabled after 40 consecutive failures in GitLab 17.11.

> [!flag]
> The availability of this feature is controlled by a feature flag.
> For more information, see the history.

GitLab automatically disables project or group webhooks that fail four consecutive times.

To view auto-disabled webhooks:

1. In the top bar, select Search or go to and find your project or group.
1. In the left sidebar, select Settings > Webhooks.

In the webhook list, auto-disabled webhooks display as:

- Temporarily disabled if they fail four consecutive times
- Disabled if they fail 40 consecutive times

#### Temporarily disabled webhooks

Webhooks are temporarily disabled if they fail four consecutive times.
If webhooks fail 40 consecutive times, they become permanently disabled.

Failure occurs when:

- The webhook receiver returns a response code in the 4xx or 5xx range.
- The webhook experiences a timeout when attempting to connect to the webhook receiver.
- The webhook encounters other HTTP errors.

Temporarily disabled webhooks are initially disabled for one minute,
with the duration extending on subsequent failures up to 24 hours.
After this period has elapsed, these webhooks are automatically re-enabled.

#### Permanently disabled webhooks

## Auto-disabled webhooks (cont. 1)

Webhooks are permanently disabled if they fail 40 consecutive times.
Unlike temporarily disabled webhooks, these webhooks are not automatically re-enabled.

Webhooks that were permanently disabled in GitLab 17.10 and earlier underwent a data migration.
These webhooks might display four failures in Recent events
even though the UI might state they have 40 failures.

#### Re-enable disabled webhooks

To re-enable a disabled webhook, send a test request.
The webhook is re-enabled if the test request returns a response code in the 2xx range.

## Delivery headers

- Idempotency-Key header [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/388692) in GitLab 17.4.
- webhook-id and webhook-timestamp headers [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/19367) in GitLab 19.0.
- webhook-signature header [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/19367) in GitLab 19.0 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named webhook_signing_token. Enabled by default.
- Feature flag webhook_signing_token [removed](https://gitlab.com/gitlab-org/gitlab/-/issues/596374) in GitLab 19.1.

GitLab includes the following headers in webhook requests to your endpoint.
