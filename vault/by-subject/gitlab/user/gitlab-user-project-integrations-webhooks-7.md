---
title: "Webhooks: Webhook receiver requirements"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/webhooks
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Webhooks: Webhook receiver requirements."
relates_to: ["gitlab-user-project-integrations-webhooks", "gitlab-user-project-integrations-webhooks-6", "gitlab-user-project-integrations-webhooks-8"]
---

# Webhooks

> Source: https://docs.gitlab.com/user/project/integrations/webhooks · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Webhooks: Webhook receiver requirements.

## Webhook receiver requirements

Implement fast and stable webhook receiver endpoints to ensure reliable webhook delivery.

Slow, unstable, or incorrectly configured receivers might be disabled automatically.
Invalid HTTP responses are treated as failed requests.

To optimize your webhook receivers:

1. Respond quickly with a `200` or `201` status:
   - Avoid processing webhooks in the same request.
   - Use a queue to handle webhooks after receiving them.
   - Respond before the timeout limit to prevent automatic disabling on GitLab.com.
1. Handle potential duplicate events:
   - Prepare for duplicate events if a webhook times out.
   - Ensure your endpoint is consistently fast and stable.
1. Minimize response headers and body:
   - GitLab stores response headers and body for later inspection.
   - Limit the number and size of returned headers.
   - Consider responding with an empty body.
1. Use appropriate status codes:
   - Return client error status responses (`4xx` range) only for misconfigured webhooks.
   - For unsupported events, return `400` or ignore the payload.
   - Avoid `500` server error responses for handled events.

## Auto-disabled webhooks

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/385902) for group webhooks in GitLab 15.10.
- [Disabled on GitLab Self-Managed](https://gitlab.com/gitlab-org/gitlab/-/issues/390157) for project webhooks in GitLab 15.10 [with a feature flag](../../../administration/feature_flags/_index.md) named `auto_disabling_web_hooks`.
- **Fails to connect** and **Failing to connect** [renamed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/166329) to **Disabled** and **Temporarily disabled** in GitLab 17.11.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/166329) to become permanently disabled after 40 consecutive failures in GitLab 17.11.

{{< /history >}}

> [!flag]
> The availability of this feature is controlled by a feature flag.
> For more information, see the history.

GitLab automatically disables project or group webhooks that fail four consecutive times.

To view auto-disabled webhooks:

1. In the top bar, select **Search or go to** and find your project or group.
1. In the left sidebar, select **Settings** > **Webhooks**.

In the webhook list, auto-disabled webhooks display as:

- **Temporarily disabled** if they fail four consecutive times
- **Disabled** if they fail 40 consecutive times

![Webhook list showing disabled and temporarily disabled status badges.](img/failed_badges_v17_11.png)

#### Temporarily disabled webhooks

Webhooks are temporarily disabled if they fail four consecutive times.
If webhooks fail 40 consecutive times, they become permanently disabled.

Failure occurs when:

- The webhook receiver returns a response code in the `4xx` or `5xx` range.
- The webhook experiences a timeout when attempting to connect to the webhook receiver.
- The webhook encounters other HTTP errors.

Temporarily disabled webhooks are initially disabled for one minute,
with the duration extending on subsequent failures up to 24 hours.
After this period has elapsed, these webhooks are automatically re-enabled.

## Auto-disabled webhooks (cont. 1)

#### Permanently disabled webhooks

Webhooks are permanently disabled if they fail 40 consecutive times.
Unlike temporarily disabled webhooks, these webhooks are not automatically re-enabled.

Webhooks that were permanently disabled in GitLab 17.10 and earlier underwent a data migration.
These webhooks might display four failures in **Recent events**
even though the UI might state they have 40 failures.

#### Re-enable disabled webhooks

To re-enable a disabled webhook, send a test request.
The webhook is re-enabled if the test request returns a response code in the `2xx` range.
