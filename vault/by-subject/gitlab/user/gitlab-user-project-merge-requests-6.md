---
title: "Merge requests: Manage comment threads"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/merge_requests
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Merge requests: Manage comment threads."
relates_to: ["gitlab-user-project-merge-requests", "gitlab-user-project-merge-requests-5", "gitlab-user-project-merge-requests-7"]
---

# Merge requests

> Source: https://docs.gitlab.com/user/project/merge_requests · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Merge requests: Manage comment threads.

## Manage comment threads

Discussions in a merge request include single comments and threads of comments. Open (unresolved)
threads block the merge of a merge request, but single comments do not. When a discussion in a thread
is finished, [resolve the thread](../../discussions/_index.md#resolve-a-thread) to collapse its display.
If a comment thread is important but should not block the merge request, move it to an issue to
continue the discussion.

## Expand all threads

GitLab shows the number of open threads in the upper-right corner of a
merge request. This merge request has three open threads:

![A merge request with three open threads and the thread management options.](img/open_threads_v18_5.png)

To see all comments in the collapsed threads, expand the threads:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Code** > **Merge requests** and find your merge request.
1. In the merge request, in the upper right, find the **Open threads**
   dropdown list, and select **Thread options** ({{< icon name="ellipsis_v" >}}).
1. Select **Show all comments**.

## Move open threads to an issue

To move open threads to a new issue, and unblock a merge request:

{{< tabs >}}

{{< tab title="Move one thread" >}}

If you have one specific open thread in a merge request, you can
create an issue to resolve it separately:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Code** > **Merge requests** and find your merge request.
1. In the merge request, find the thread you want to move.
1. Below the last reply to the thread, next to **Resolve thread**, select
   **Create issue to resolve thread** ({{< icon name="work-item-new" >}}).
1. Fill out the fields in the new issue, and select **Create issue**.

GitLab marks the thread as resolved, and adds a link from the merge request to
the new issue.

{{< /tab >}}

{{< tab title="Move all open threads" >}}

If you have multiple open threads in a merge request, you can
create an issue to resolve them separately:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Code** > **Merge requests** and find your merge request.
1. In the merge request, in the upper right, find the **Open threads**
   dropdown list, and select **Thread options** ({{< icon name="ellipsis_v" >}}).
1. Select **Resolve all with new issue**.
1. Fill out the fields in the new issue, and select **Create issue**.

GitLab marks all threads as resolved, and adds a link from the merge request to
the new issue.

{{< /tab >}}

{{< /tabs >}}

## Prevent merge unless all threads are resolved

You can prevent merge requests from merging while threads remain open.
When you turn on this setting, the **Open threads** counter in a merge request
appears in orange while at least one thread remains open.

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Settings** > **Merge requests**.
1. In the **Merge checks** section, select the **All threads must be resolved** checkbox.
1. Select **Save changes**.

## Automatically resolve threads when they become outdated

You can configure merge requests to automatically resolve threads when a new push
changes the lines those threads describe.

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Settings** > **Merge requests**.
1. In the **Merge options** section, select
   **Automatically resolve merge request diff threads when they become outdated**.
1. Select **Save changes**.

Threads are now resolved if a push makes a diff section outdated.
Threads on unchanged lines and top-level resolvable threads are not resolved.
