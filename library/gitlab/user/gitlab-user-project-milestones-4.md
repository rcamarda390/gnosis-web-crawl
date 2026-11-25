---
title: "Milestones: Filter issues and merge requests by milestone"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/milestones
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Milestones: Filter issues and merge requests by milestone."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-milestones.md
  - by-subject/gitlab/user/gitlab-user-project-milestones-3.md
---

# Milestones

> Source: https://docs.gitlab.com/user/project/milestones · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Milestones: Filter issues and merge requests by milestone.

## Filter issues and merge requests by milestone

### Filters in list pages

You can filter by both group and project milestones from the project and group issue/merge request list pages.

### Filters in issue boards

From [project issue boards](https://docs.gitlab.com/user/issue_board.md), you can filter by both group milestones and project
milestones in:

- [Search and filter bar](https://docs.gitlab.com/user/issue_board.md#filter-issues)
- [Issue board configuration](https://docs.gitlab.com/user/issue_board.md#configurable-issue-boards)

From [group issue boards](https://docs.gitlab.com/user/issue_board.md#group-issue-boards), you can filter by only group milestones in:

- [Search and filter bar](https://docs.gitlab.com/user/issue_board.md#filter-issues)
- [Issue board configuration](https://docs.gitlab.com/user/issue_board.md#configurable-issue-boards)

### Special milestone filters

- Logic for Started and Upcoming filters [changed](https://gitlab.com/gitlab-org/gitlab/-/issues/429728) in GitLab 18.0.

When filtering by milestone, in addition to choosing a specific project milestone or group milestone, you can choose a special milestone filter.

- None: Show issues or merge requests with no assigned milestone.
- Any: Show issues or merge requests with an assigned milestone.
- Upcoming: Show issues or merge requests with an open assigned milestone starting in the future.
- Started: Show issues or merge requests with an open assigned milestone that overlaps with the current date. The
  list excludes milestones without a defined start and due date.
