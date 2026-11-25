---
title: "Wiki: Restore a page template to a previous version"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/wiki
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Wiki: Restore a page template to a previous version."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-wiki.md
  - by-subject/gitlab/user/gitlab-user-project-wiki-5.md
  - by-subject/gitlab/user/gitlab-user-project-wiki-7.md
---

# Wiki

> Source: https://docs.gitlab.com/user/project/wiki · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Wiki: Restore a page template to a previous version.

## Restore a page template to a previous version

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/383833) in GitLab 18.6.

You can restore a wiki page template to any previous version from its history.
This creates a new version with the restored content while preserving the full version history.

Prerequisites:

- You must have the Developer, Maintainer, or Owner role.

To restore a wiki page template to a previous version:

1. In the top bar, select and find your project or group.
1. In the left sidebar, select >.
1. Select , then.
1. Select a template.
1. Select , then.
1. Select the version you want to restore.
1. In the upper right, select.
1. In the commit dialog, add a to describe why you're restoring this version.
1. Select.

The page template is restored to the selected version. All previous versions remain in the page history.

You can also restore wiki pages using the same process.

## Wiki page subscriptions

The wiki page subscriptions feature allows you to receive notifications when changes are made to wiki pages you're interested in.
This feature can enhance collaboration by keeping team members informed about updates to important documentation.

You can subscribe to specific wiki pages to receive notifications when someone:

- Adds a comment to the page
- Replies to a comment

### Subscribe to a wiki page

1. Open the wiki page you want to follow.
1. In the upper-right corner, next to, select the bell icon .
1. Select the bell icon again to unsubscribe.

When you change your subscription status, GitLab shows a confirmation message:

- If subscribed, Notifications turned on
- If unsubscribed, Notifications turned off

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
- Previous revisions, by selecting a revision number in the column.

To view the changes for a wiki page:

1. In the top bar, select and find your project or group.
1. In the left sidebar, select >.
1. Go to the page you want to view history for.
1. Select , then.

## History of moved or renamed pages

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/25083) in GitLab 19.5 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named wiki_page_history_follow_renames. Disabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/work_items/632767) in GitLab 19.6. Feature flag wiki_page_history_follow_renames removed.

When you move or rename a wiki page, the page history includes the versions
from before the move. You can view, compare, and restore these versions
like any other version. When you restore a version from before the move, GitLab saves the
restored content at the current path of the page.

The history follows a move or rename when either:

- You move or rename the page in GitLab.
- You move or rename the page locally with Git, and Git detects the change as a rename.
  Git might not detect a rename if the same commit also changes most of the page content.

If a page has more than 1,000 versions, the history shows only the versions of the page
at its current path.
