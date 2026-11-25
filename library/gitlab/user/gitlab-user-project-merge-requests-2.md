---
title: "Merge requests: View merge requests"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/merge_requests
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Merge requests: View merge requests."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-merge-requests.md
  - by-subject/gitlab/user/gitlab-user-project-merge-requests-3.md
---

# Merge requests

> Source: https://docs.gitlab.com/user/project/merge_requests · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Merge requests: View merge requests.

## View merge requests

You can view merge requests for your project, group, or yourself.

For yourself:

To view all merge requests that require your participation, use one of the following:

- Keyboard shortcut: <kbd>Shift</kbd>+<kbd>M</kbd>
- In the left sidebar, select Merge requests.
- In the top bar, select Search or go to. From the dropdown list, select Merge requests.

For a project:

To view all merge requests for a project:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Code > Merge requests.

Or, to use a keyboard shortcut, press <kbd>g</kbd>+<kbd>m</kbd>.

For all projects in a group:

To view merge requests for all projects in a group:

1. In the top bar, select Search or go to and find your group.
1. In the left sidebar, select Code > Merge requests.

If your group contains subgroups, this view also displays merge requests from the subgroup projects.

For a file:

When you view a file in your repository, GitLab shows a badge with the number of open merge requests
that target the current branch and modify the file. The badge helps you identify files that have pending changes.

The availability of this feature is controlled by a feature flag.
For more information, see [view open merge requests for a file](https://docs.gitlab.com/user/repository/files/_index.md#view-open-merge-requests-for-a-file).

To view the open merge requests for a file:

1. In the top bar, select Search or go to and find your project.
1. Go to the file you want to view.
1. In the upper right of the screen, next to the filename, look for the green badge with the number
   of Open merge requests.
1. Select the badge to see a list of open merge requests created in the past 30 days.
1. Select any merge request in the list to go to that merge request.

## Subscribe to an RSS feed of the merge request list

To subscribe to an RSS feed of a project's merge request list:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Code > Merge requests.
1. In the upper-right corner, select Actions > Subscribe to RSS feed.

To subscribe to an RSS feed of a group's merge request list, follow the same steps. In the top
bar, select Search or go to and find your group instead of a project.

The feed URL contains a [feed token](https://docs.gitlab.com/security/tokens/_index.md#feed-token) that
authenticates you as the feed reader.

## Filter the list of merge requests

- Filter by merged by [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/140002) in GitLab 16.9. Available only when the feature flag mr_merge_user_filter is enabled.
- Filter by merged by [generally available](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/142666) in GitLab 17.0. Feature flag mr_merge_user_filter removed.
- Filter by merged before and merged after [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/209458) in GitLab 18.6.

To filter the list of merge requests:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Code > Merge requests.
1. Above the list of merge requests, select Search or filter results.
1. From the dropdown list, select the attribute you want to filter by. Some examples:
   - By environment or deployment date.
   - ID: Enter filter #30 to return only merge request 30.
   - User filters:
     - Approved by, for merge requests already approved by a user. Premium and Ultimate only.
     - Approver, for merge requests that this user is eligible to approve.
       (For more information, read about [Code Owners](https://docs.gitlab.com/user/codeowners/_index.md)). Premium and Ultimate only.
     - Merged by, for merge requests merged by this user.
     - Reviewer, for merge requests reviewed by this user.
1. Select or type the operator to use for filtering the attribute. The following operators are
   available:
   - =: Is
   - !=: Is not
1. Enter the text to filter the attribute by.
   You can filter some attributes by None or Any.
1. Repeat this process to filter by more attributes, joined by a logical
   AND.
1. Select a Sort direction, either for descending order,
   or for ascending order.
