---
title: "Wiki: Wiki page subscriptions"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/wiki
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Wiki: Wiki page subscriptions."
relates_to: ["gitlab-user-project-wiki", "gitlab-user-project-wiki-6", "gitlab-user-project-wiki-8"]
---

# Wiki

> Source: https://docs.gitlab.com/user/project/wiki · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Wiki: Wiki page subscriptions.

## Wiki page subscriptions

The wiki page subscriptions feature allows you to receive notifications when changes are made to wiki pages you're interested in.
This feature can enhance collaboration by keeping team members informed about updates to important documentation.

You can subscribe to specific wiki pages to receive notifications when someone:

- Adds a comment to the page
- Replies to a comment

### Subscribe to a wiki page

1. Open the wiki page you want to follow.
1. In the upper-right corner, next to **Edit**, select the bell icon ({{< icon name="notifications" >}}).
1. Select the bell icon ({{< icon name="notifications-off" >}}) again to unsubscribe.

When you change your subscription status, GitLab shows a confirmation message:

- If subscribed, `Notifications turned on`
- If unsubscribed, `Notifications turned off`

### Subscription permissions

Any user with access to view a wiki page can subscribe to it. Your subscription status is personal and doesn't affect other users.

### Notification settings

Notifications follow your project notification settings. They are delivered through your configured notification channels.

## View history of a wiki page

The changes of a wiki page over time are recorded in the wiki's Git repository.
The history page shows:

- The revision of the page.
- The page author.
- The commit message.
- The last update.
- Previous revisions, by selecting a revision number in the **Page version** column.

To view the changes for a wiki page:

1. In the top bar, select **Search or go to** and find your project or group.
1. In the left sidebar, select **Plan** > **Wiki**.
1. Go to the page you want to view history for.
1. Select **Wiki actions** ({{< icon name="ellipsis_v" >}}), then **Page history**.

## View changes between page versions

You can see the changes made in a version of a wiki page, similar to versioned diff file views:

1. In the top bar, select **Search or go to** and find your project or group.
1. In the left sidebar, select **Plan** > **Wiki**.
1. Go to the wiki page you're interested in.
1. Select **Wiki actions** ({{< icon name="ellipsis_v" >}}), then **Page history** to see all page versions.
1. Select the commit message in the **Diff** column for the version you're interested in.

## Restore a wiki page to a previous version

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/383833) in GitLab 18.6.

{{< /history >}}

You can restore a wiki page to any previous version from its history.
This creates a new version with the restored content while preserving the full version history.

Prerequisites:

- You must have the Developer, Maintainer, or Owner role.

To restore a wiki page to a previous version:

1. In the top bar, select **Search or go to** and find your project or group.
1. In the left sidebar, select **Plan** > **Wiki**.
1. Go to the page you want to restore.
1. Select **Wiki actions** ({{< icon name="ellipsis_v" >}}), then **Page history**.
1. Select the version you want to restore.
1. In the upper right, select **Restore this version**.
1. In the commit dialog, add a **Commit message** to describe why you're restoring this version.
1. Select **Restore**.

The page is restored to the selected version. All previous versions remain in the page history.

You can also [restore wiki page templates](#restore-a-page-template-to-a-previous-version) using the same process.
