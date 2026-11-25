---
title: "Comments and threads"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/discussions
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Comments and threads."
relates_to:
  - by-subject/gitlab/user/gitlab-user-discussions-2.md
---

# Comments and threads

> Source: https://docs.gitlab.com/user/discussions · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Comments and threads.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

- Comments and threads on Wiki pages [introduced](https://gitlab.com/groups/gitlab-org/-/epics/14461) in GitLab 17.7 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named wiki_comments. Disabled by default.
- Comments and threads on Wiki pages [generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/502847) in GitLab 17.9. Feature flag wiki_comments removed.

GitLab encourages communication through comments, threads, and
[suggesting changes for code](https://docs.gitlab.com/project/merge_requests/reviews/suggestions.md).
Comments support [Markdown](by-subject/gitlab/user/gitlab-user-markdown.md) and [quick actions](by-subject/gitlab/user/gitlab-user-project-quick-actions.md).

Two types of comments are available:

- A standard comment.
- A comment in a thread, which you can [resolve](by-subject/gitlab/user/gitlab-user-project-merge-requests.md).

You can [suggest code changes](https://docs.gitlab.com/project/merge_requests/reviews/suggestions.md) in your commit diff comment,
which the user can accept through the user interface.

## Places you can add comments

You can create comments in places like:

- Commit diffs.
- Commits.
- Designs.
- Epics.
- Issues.
- Merge requests.
- Snippets.
- Tasks.
- OKRs.
- Wiki pages.

Each object can have as many as 5,000 comments.

## Mentions

You can mention a user or a group (including [subgroups](https://docs.gitlab.com/group/subgroups/_index.md#mention-subgroups)) in your GitLab
instance with @username or @groupname. GitLab notifies all mentioned users with to-do items and emails.
Users can change this setting for themselves in the [notification settings](https://docs.gitlab.com/profile/notifications.md).

You can quickly see which comments involve you, because GitLab highlights
mentions for yourself (the current, authenticated user) in a different color.

When you mention someone, in a work item or merge request, they become a [participant](https://docs.gitlab.com/participants.md).

## Mentioning all members

- [Flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named disable_all_mention [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/110586) in GitLab 16.1. Enabled on GitLab.com. Disabled on GitLab Self-Managed and GitLab Dedicated.
- [Enabled on GitLab Self-Managed and GitLab Dedicated](https://gitlab.com/gitlab-org/gitlab/-/work_items/415280) in GitLab 18.8.5.
- [Removed](https://gitlab.com/gitlab-org/gitlab/-/work_items/415280) feature flag disable_all_mention in GitLab 19.0.

Avoid mentioning @all in comments and descriptions. @all mentions more than
just the participants of the project, issue, or merge request, but all members
of that project's parent group. All these users receive an email notification
and a to-do item, and might interpret it as spam.

Typing @all in comments and descriptions results in plain text instead of mentioning all users.
Existing @all mentions in Markdown text from before this change are unchanged and remain as links.

You can disable notifications and mentions in [group settings](https://docs.gitlab.com/group/manage.md#disable-email-notifications).

## Mention a group in an issue or merge request

When you mention a group in a comment, every member of the group gets a to-do item
added to their to-do list.

1. In the top bar, select Search or go to and find your project.
1. Go to your merge request or issue:
   - For merge requests, select Code > Merge requests, and find your merge request.
   - For issues, select Plan > Work items, and find your issue.
1. In a comment, type @ followed by the user, group, or subgroup namespace.
   For example, @alex, @alex-team, or @alex-team/marketing.
1. Select Comment.

GitLab creates a to-do item for all the group and subgroup members.

For more information, see [mention subgroups](https://docs.gitlab.com/group/subgroups/_index.md#mention-subgroups).
