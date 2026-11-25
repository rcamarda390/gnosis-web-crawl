---
title: "Comments and threads: Create a thread without replying to a comment"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/discussions
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Comments and threads: Create a thread without replying to a comment."
relates_to:
  - by-subject/gitlab/user/gitlab-user-discussions.md
  - by-subject/gitlab/user/gitlab-user-discussions-4.md
---

# Comments and threads

> Source: https://docs.gitlab.com/user/discussions · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Comments and threads: Create a thread without replying to a comment.

## Create a thread without replying to a comment

You can create a thread without replying to a standard comment.

Prerequisites:

- You must have the Guest, Planner, Reporter, Developer, Maintainer, or Owner role.
- You must be in a merge request, commit, or snippet.

To create a thread:

1. Enter a comment.
1. Below the comment, to the right of Comment, select the down arrow .
1. From the list, select Start thread.
1. Select Start thread again.

Create a thread

## Resolve a thread

- Resolvable threads for tasks, objectives, and key results [generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/458818) in GitLab 17.3.
- Resolvable threads for epics:
  - [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/458818) in GitLab 17.5. [The new look for epics](https://docs.gitlab.com/group/epics/_index.md#epics-as-work-items) must be enabled.
  - [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/468310) in GitLab 18.1.
- Resolvable threads with no replies in work items [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/632312) in GitLab 19.6.

When a conversation is complete, you can resolve the thread. Resolved threads are collapsed, but users can still add comments.

You can resolve a thread before anyone replies to it.
You can't resolve a standard comment until someone replies to it and it becomes a thread.

Resolved threads can be reopened later by any user who has permission to resolve threads. To reopen a resolved thread, expand the thread and select Reopen thread.

Prerequisites:

- You must be in an epic, issue, task, objective, key result, or merge request.
- You must have the Developer, Maintainer, or Owner role or be the author of the issue or merge request.

To resolve a thread:

1. Go to the thread.
1. Do one of the following:
   - In the upper-right corner of the original comment, select Resolve thread .
   - Below the last reply, in the Reply field, select Resolve thread.
   - Below the last reply, in the Reply field, enter text, select the Resolve thread checkbox, and select Add comment now.

The same actions can be performed to reopen a thread.

Merge requests provide more flexible [thread management options](by-subject/gitlab/user/gitlab-user-project-merge-requests.md),
such as:

- Move open threads to a new issue.
- Prevent merging until all threads are resolved.

## Summarize issue discussions with GitLab Duo Chat

- Tier: Premium, Ultimate
- Add-on: GitLab Duo Enterprise, GitLab Duo with Amazon Q
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

Model information:

- [Default LLM](by-subject/gitlab/user/gitlab-user-gitlab-duo-model-selection.md)
- LLM for Amazon Q: Amazon Q Developer
- Available on [GitLab Duo with self-hosted models](https://docs.gitlab.com/administration/gitlab_duo_self_hosted/_index.md)

- [Moved](https://gitlab.com/gitlab-org/gitlab/-/issues/454550) to GitLab Duo and changed to [beta](https://docs.gitlab.com/policy/development_stages_support.md#beta) in GitLab 17.3 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named summarize_notes_with_duo. Disabled by default.
- [Enabled by default](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/162122) in GitLab 17.4.
- Feature flag summarize_notes_with_duo [removed](https://gitlab.com/gitlab-org/gitlab/-/work_items/477886) in GitLab 17.5.
- Changed to require GitLab Duo add-on in GitLab 17.6 and later.
- Changed to include Premium in GitLab 18.0.

Generate a summary of discussions on an issue.

<i class="fa-youtube-play" aria-hidden="true"></i> [Watch an overview](https://www.youtube.com/watch?v=IcdxLfTIUgc)

Prerequisites:

- You must have permission to view the issue.

To generate a summary of issue discussions:

1. In an issue, scroll to the Activity section.
1. Select View summary.

The comments in the issue are summarized in as many as 10 list items.
You can ask follow-up questions based on the response.

Data usage: When you use this feature, the text of all comments on the issue are sent to
the large language model.
