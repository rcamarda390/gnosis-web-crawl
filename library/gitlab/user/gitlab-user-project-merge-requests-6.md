---
title: "Merge requests: Automatically resolve threads when they become outdated"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/merge_requests
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Merge requests: Automatically resolve threads when they become outdated."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-merge-requests.md
  - by-subject/gitlab/user/gitlab-user-project-merge-requests-5.md
---

# Merge requests

> Source: https://docs.gitlab.com/user/project/merge_requests · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Merge requests: Automatically resolve threads when they become outdated.

## Automatically resolve threads when they become outdated

You can configure merge requests to automatically resolve threads when a new push
changes the lines those threads describe.

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Settings > Merge requests.
1. In the Merge options section, select
   Automatically resolve merge request diff threads when they become outdated.
1. Select Save changes.

Threads are now resolved if a push makes a diff section outdated.
Threads on unchanged lines and top-level resolvable threads are not resolved.

## Move notifications and to-dos

- Tier: Free, Premium, Ultimate
- Offering: GitLab Self-Managed

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/132678) in GitLab 16.5 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named notifications_todos_buttons. Disabled by default.
- [Issues, incidents](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/133474), and [epics](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/133881) also updated.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/426305) in GitLab 19.3. Feature flag notifications_todos_buttons removed.

The notifications and to-do item buttons appear in the upper-right corner of the page.

- On merge requests, these buttons appear to the far right of the tabs.
- On issues, incidents, and epics, these buttons appear at the top of the right sidebar.

## Related topics

- [Protect your repository](https://docs.gitlab.com/user/repository/protect.md)
- [Review a merge request](https://docs.gitlab.com/user/project/reviews/_index.md)
- [Stacked merge requests](https://docs.gitlab.com/user/project/reviews/stacked_merge_requests.md)
- [Authorization for merge requests](https://docs.gitlab.com/user/project/authorization_for_merge_requests.md)
- [Testing and reports](by-subject/gitlab/ci/gitlab-ci-testing.md)
- [Comments and threads](by-subject/gitlab/user/gitlab-user-discussions.md)
- [Suggest code changes](https://docs.gitlab.com/user/project/reviews/suggestions.md)
- [CI/CD pipelines](by-subject/gitlab/general/gitlab-ci.md)
- [Push options](https://docs.gitlab.com/topics/git/commit.md) for merge requests
- [Merge request title validation](https://docs.gitlab.com/user/project/title_validation.md)
