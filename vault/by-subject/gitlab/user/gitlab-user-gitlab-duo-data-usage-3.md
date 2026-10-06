---
title: "GitLab Duo data usage: Share group usage data with GitLab"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo/data_usage
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab Duo data usage: Share group usage data with GitLab."
relates_to: ["gitlab-user-gitlab-duo-data-usage", "gitlab-user-gitlab-duo-data-usage-2"]
---

# GitLab Duo data usage

> Source: https://docs.gitlab.com/user/gitlab_duo/data_usage · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab Duo data usage: Share group usage data with GitLab.

## Share group usage data with GitLab

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/587976) in GitLab 18.9.1.

{{< /history >}}

To help improve service quality, you can share usage data about GitLab Duo Agent Platform features with GitLab.

After you turn on data collection, AI interactions from all projects and subgroups in your namespace are logged with GitLab.
This data is used exclusively for service improvement and debugging, and not for training AI models.

You can also turn on usage data collection [for an instance](../../administration/gitlab_duo/configure/_index.md#share-usage-data-with-gitlab)

Prerequisites:

- Have GitLab 18.9.1 or later.
- Have the Owner role for a top-level group.
- On GitLab.com, your group must [have GitLab Duo enabled](turn_on_off.md#turn-gitlab-duo-on-or-off).

To turn on data collection for your group:

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Settings** > **GitLab Duo**.
1. Select **Change configuration**.
1. Under **Data collection**, select the **Collect usage data** checkbox.
1. Select **Save changes**.

### Agent Platform usage data

When you turn on data collection, the following data is logged:

- Full prompt and response text from interactions with GitLab Duo.
- Session context, including sessions that were ongoing at the time the setting is enabled.
- Model metadata (model version, token counts, latency).
- Tool calls and their results.
- Session IDs to correlate with user feedback.

The following information is not included in logs, unless users include it in their own prompts:

- User IDs or usernames.
- Email addresses or personal identifiers.
- Project or namespace identifiers.

GitLab does not remove identifiers that users have included in their prompt.

## Prompt caching

Prompt caching improves latency by avoiding the reprocessing of cached prompt and input data.
When you turn on prompt caching, the model vendor temporarily stores prompt data in memory.
The cached data is never logged to any persistent storage.

For both Agent Platform features that use the prompt registry and Code Suggestions,
token caching is automatically turned on for supported models.

### Turn off prompt caching

By default, prompt caching is turned on.
You can turn prompt caching off for a top-level group or an instance.

{{< tabs >}}

{{< tab title="For a top-level group" >}}

Prerequisites:

- The Owner role for the top-level group.

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Settings** > **GitLab Duo**.
1. Select **Change configuration**.
1. In the **Data and privacy** section, under **Prompt cache**, clear the **Turn on prompt caching** checkbox.
1. Select **Save changes**.

{{< /tab >}}

{{< tab title="For an instance" >}}

Prerequisites:

- Administrator access.

1. In the upper-right corner, select **Admin**.
1. In the left sidebar, select **GitLab Duo**.
1. Select **Change configuration**.
1. In the **Data and privacy** section, under **Prompt cache**, clear the **Turn on prompt caching** checkbox.
1. Select **Save changes**.

{{< /tab >}}

{{< /tabs >}}
