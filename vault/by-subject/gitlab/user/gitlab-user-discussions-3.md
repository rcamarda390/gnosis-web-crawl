---
title: "Comments and threads: Reply to a comment by sending email"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/discussions
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Comments and threads: Reply to a comment by sending email."
relates_to: ["gitlab-user-discussions", "gitlab-user-discussions-2", "gitlab-user-discussions-4"]
---

# Comments and threads

> Source: https://docs.gitlab.com/user/discussions · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Comments and threads: Reply to a comment by sending email.

## Reply to a comment by sending email

If you have ["reply by email"](../../administration/reply_by_email.md) configured,
you can reply to comments by sending an email.

- When you reply to a standard comment, it creates another standard comment.
- When you reply to a threaded comment, it creates a reply in the thread.
- When you [send an email to an issue email address](../project/issues/managing_issues.md#copy-issue-email-address),
  it creates a standard comment.

You can use [Markdown](../markdown.md) and [quick actions](../project/quick_actions.md) in your email replies.

### Comment reply expiration

Email replies that create standard or threaded comments are subject to a two-year
[retention policy](../../administration/reply_by_email.md#retention-policy-for-notifications).

## Edit a comment

You can edit your own comment at any time.
Anyone with the Maintainer or Owner role can also edit a comment made by someone else.

To edit a comment:

1. On the comment, select **Edit comment** ({{< icon name="pencil" >}}).
1. Make your edits.
1. Select **Save changes**.

### Edit a comment to add a mention

{{< history >}}

- Sending notification emails [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/224837) in GitLab 18.10 [with a feature flag](../../administration/feature_flags/_index.md) named `email_on_added_mentions`. Disabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/591869) in GitLab 18.11. Feature flag `email_on_added_mentions` removed.

{{< /history >}}

By default, when you mention a user, GitLab [creates a to-do item](../todos.md#actions-that-create-to-do-items)
for them, and sends them a [notification email](../profile/notifications.md).

If you edit an existing comment to add a user mention that wasn't there before, GitLab:

- Creates a to-do item for the mentioned user.
- Sends a notification email to the mentioned user.

## Prevent comments by locking the discussion

You can prevent public comments in an issue or merge request.
When you do, only project members can add and edit comments.

Prerequisites:

- In merge requests, you must have the Developer, Maintainer, or Owner role.
- In issues, you must have the Planner, Reporter, Developer, Maintainer, or Owner role.

To lock an issue or merge request:

1. In the top bar, select **Search or go to** and find your project.
1. Go to your merge request or issue:
   - For merge requests, select **Code** > **Merge requests**, and find your merge request.
   - For issues, select **Plan** > **Work items**, and find your issue.
1. In the upper-right corner, select **Merge request actions** or **Issue actions**
   ({{< icon name="ellipsis_v" >}}), then select **Lock discussion**.

GitLab adds a system note to the page details.

You must unlock all locked discussions in closed issues or merge requests before you can
reopen the issue or merge request.

## Comments on confidential items

Only users with permission to access a confidential item receive notifications for comments on the item.
If the item was not previously confidential, users without access may appear as participants. These users do not receive notifications while the item is confidential.

Who can be notified:

- Users assigned to the item, regardless of role.
- Users who authored the item, if they have the Guest, Planner, Reporter, Developer, Maintainer, or Owner role.
- Users with the Planner, Reporter, Developer, Maintainer, or Owner role in the group or project the item belongs to.
