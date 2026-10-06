---
title: "Webhooks"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/webhooks
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Webhooks."
relates_to: ["gitlab-user-project-integrations-webhooks-2"]
---

# Webhooks

> Source: https://docs.gitlab.com/user/project/integrations/webhooks · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Webhooks.

{{< details >}}

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

Webhooks connect GitLab to your other tools and systems through real-time notifications.
When important events happen in GitLab, webhooks send that information directly to your external applications.
Build automation workflows by reacting to merge requests, code pushes, and issue updates.

With webhooks, your team stays synchronized as changes occur:

- External issue trackers update automatically when GitLab issues change.
- Chat applications notify team members about pipeline completions.
- Custom scripts deploy applications when code reaches the main branch.
- Monitoring systems track development activity across your entire organization.

## Webhook events

Various events in GitLab can trigger webhooks. For example:

- Pushing code to a repository.
- Posting a comment on an issue.
- Creating a merge request.

## Webhook limits

GitLab.com enforces [webhook limits](../../gitlab_com/_index.md#webhooks), including:

- Maximum number of webhooks per project or group.
- Number of webhook calls per minute.
- Webhook timeout duration.

For GitLab Self-Managed, administrators can modify these limits.

### Push event limits

GitLab limits webhook triggers for push events that include multiple changes:

- Default limit: 3 branches or tags per push.
- Behavior when exceeded: No webhooks are triggered for the entire push event.
- Applies to: Both project webhooks and system hooks.
- Configuration: GitLab Self-Managed administrators can modify the `push_event_hooks_limit`
  setting through the application settings API.

If you frequently push multiple tags or branches simultaneously and need webhook
notifications, contact your GitLab administrator to increase this limit.

## Group webhooks

{{< details >}}

- Tier: Premium, Ultimate

{{< /details >}}

Group webhooks are custom HTTP callbacks that send notifications for events across all projects in a group and its subgroups.

### Types of group webhook events

You can configure group webhooks to listen for:

- All events that occur in projects in the group and subgroups
- Group-specific events, including group member events, project events, and subgroup events

### Webhooks in both a project and a group

If you configure identical webhooks in both a group and a project in that group,
both webhooks are triggered for events in that project.
This allows for flexible event handling at different levels of your GitLab organization.

## Configure webhooks

Create and configure webhooks in GitLab to integrate with your project's workflow.
Use these features to set up webhooks that meet your specific requirements.

## Create a webhook

{{< history >}}

- **Signing token** text box [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/19367) in GitLab 19.0 [with a feature flag](../../../administration/feature_flags/_index.md) named `webhook_signing_token`. Enabled by default.
- Feature flag `webhook_signing_token` [removed](https://gitlab.com/gitlab-org/gitlab/-/issues/596374) in GitLab 19.1.

{{< /history >}}

For new webhooks, use a signing token instead of a secret token. The signing token computes
an HMAC-SHA256 signature over the payload, so your endpoint can verify both the authenticity
and integrity of the request. The secret token only provides a plain-text value in a header,
which offers weaker guarantees. The secret token is not recommended for new webhooks.

Create a webhook to send notifications about events in your project or group.

Prerequisites:

- For project webhooks, you must have the Maintainer or Owner role for the project.
- For group webhooks, you must have the Owner role for the group.

To create a webhook:
