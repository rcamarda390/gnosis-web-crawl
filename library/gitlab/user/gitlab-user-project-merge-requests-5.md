---
title: "Merge requests: Filter activity in a merge request"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/merge_requests
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Merge requests: Filter activity in a merge request."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-merge-requests.md
  - by-subject/gitlab/user/gitlab-user-project-merge-requests-4.md
  - by-subject/gitlab/user/gitlab-user-project-merge-requests-6.md
---

# Merge requests

> Source: https://docs.gitlab.com/user/project/merge_requests · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Merge requests: Filter activity in a merge request.

## Filter activity in a merge request

To understand the history of a merge request, filter its activity feed to show you
only the items that are relevant to you.

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Code > Merge requests.
1. Select a merge request.
1. Scroll to Activity.
1. On the right side of the page, select Activity filter to show the filter options.
   If you've already selected filter options, this field shows a summary of your
   choices, like Activity + 5 more.
1. Select the types of activity you want to see. Options include:

   - Assignees & Reviewers
   - Approvals
   - Comments (from bots)
   - Comments (from users)
   - Commits & branches
   - Edits
   - Labels
   - Lock status
   - Mentions
   - Merge request status
   - Tracking

1. Optional. Select Sort to reverse the sort order.

Your selection persists across all merge requests. You can also change the
sort order with the sort button on the right.

## Manage comment threads

Discussions in a merge request include single comments and threads of comments. Open (unresolved)
threads block the merge of a merge request, but single comments do not. When a discussion in a thread
is finished, [resolve the thread](by-subject/gitlab/user/gitlab-user-discussions.md) to collapse its display.
If a comment thread is important but should not block the merge request, move it to an issue to
continue the discussion.

## Expand all threads

GitLab shows the number of open threads in the upper-right corner of a
merge request. This merge request has three open threads:

A merge request with three open threads and the thread management options.

To see all comments in the collapsed threads, expand the threads:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Code > Merge requests and find your merge request.
1. In the merge request, in the upper right, find the Open threads
   dropdown list, and select Thread options .
1. Select Show all comments.

## Move open threads to an issue

To move open threads to a new issue, and unblock a merge request:

Move one thread:

If you have one specific open thread in a merge request, you can
create an issue to resolve it separately:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Code > Merge requests and find your merge request.
1. In the merge request, find the thread you want to move.
1. Below the last reply to the thread, next to Resolve thread, select
   Create issue to resolve thread .
1. Fill out the fields in the new issue, and select Create issue.

GitLab marks the thread as resolved, and adds a link from the merge request to
the new issue.

Move all open threads:

If you have multiple open threads in a merge request, you can
create an issue to resolve them separately:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Code > Merge requests and find your merge request.
1. In the merge request, in the upper right, find the Open threads
   dropdown list, and select Thread options .
1. Select Resolve all with new issue.
1. Fill out the fields in the new issue, and select Create issue.

GitLab marks all threads as resolved, and adds a link from the merge request to
the new issue.

## Prevent merge unless all threads are resolved

You can prevent merge requests from merging while threads remain open.
When you turn on this setting, the Open threads counter in a merge request
appears in orange while at least one thread remains open.

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Settings > Merge requests.
1. In the Merge checks section, select the All threads must be resolved checkbox.
1. Select Save changes.
