---
title: "GitLab quick actions: remove_estimate"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/quick_actions
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab quick actions: remove_estimate."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-quick-actions.md
  - by-subject/gitlab/user/gitlab-user-project-quick-actions-8.md
  - by-subject/gitlab/user/gitlab-user-project-quick-actions-10.md
---

# GitLab quick actions

> Source: https://docs.gitlab.com/user/project/quick_actions · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab quick actions: remove_estimate.

## remove_estimate

Remove the time estimate.

Availability:

- Epic
- Incident
- Issue
- Merge request

Examples:

- Remove time estimate:

  ```plaintext
  /remove_estimate
  ```

Additional details:

- /remove_time_estimate is an alias for /remove_estimate.
- To add or replace an estimate, use /estimate.

## remove_iteration

Remove the iteration.

Availability:

- Incident
- Issue

Examples:

- Remove iteration:

  ```plaintext
  /remove_iteration
  ```

Additional details:

- To set an iteration, use /iteration.

## remove_milestone

- [Introduced](https://gitlab.com/groups/gitlab-org/-/work_items/329) for epics in GitLab 18.2.

Remove the milestone.

Availability:

- Epic
- Incident
- Issue
- Merge request

Examples:

- Remove milestone:

  ```plaintext
  /remove_milestone
  ```

Additional details:

- To set the milestone, use /milestone.

## remove_parent

Remove the parent from the item.

Availability:

- Epic
- Issue
- Task
- Key Result

Examples:

- Remove parent:

  ```plaintext
  /remove_parent
  ```

Additional details:

- To set the parent item, use /set_parent.

## remove_time_spent

Remove time spent.

Availability:

- Epic
- Incident
- Issue
- Merge request

Examples:

- Remove time spent:

  ```plaintext
  /remove_time_spent
  ```

Additional details:

- To add time spent, use /spend.

## remove_zoom

Remove a Zoom meeting from an issue.

Availability:

- Issue

Examples:

- Remove Zoom meeting:

  ```plaintext
  /remove_zoom
  ```

Additional details:

- To add a Zoom meeting, use /zoom.

## reopen

Reopen the work item.

Availability:

- Epic
- Incident
- Issue
- Merge request
- Task
- Objective
- Key Result

Examples:

- Reopen a work item:

  ```plaintext
  /reopen
  ```

Additional details:

- To close a work item, use /close.

## request_review

- -lite and -standard options for Code Review Flow [introduced](https://gitlab.com/groups/gitlab-org/-/work_items/23598) as a [beta](https://docs.gitlab.com/policy/development_stages_support.md#beta) in GitLab 19.7 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named duo_code_review_standard_flow. Enabled by default.

Assign a reviewer or request a new review from one or more users.

> [!flag]
> The availability of the -lite and -standard options is controlled by a feature flag.
> For more information, see the history.

Availability:

- Merge request

Parameters:

- @user1 @user2: One or more usernames to request a review from. Usernames must be prefixed with @.
- me: Request a review from yourself.
- -lite or -standard: For @GitLabDuo only, the [review level](https://docs.gitlab.com/user/duo_agent_platform/flows/foundational_flows/code_review/_index.md#review-level) to use. Beta.

Examples:

- Request review from a single user:

  ```plaintext
  /request_review @alex
  ```

- Request a Standard review from GitLab Duo:

  ```plaintext
  /request_review @GitLabDuo -standard
  ```

- Request review from multiple users:

  ```plaintext
  /request_review @alex @sam
  ```

- Request review from yourself:

  ```plaintext
  /request_review me
  ```

Additional details:

## request_review (cont. 1)

- Can also be invoked using /assign_reviewer or /reviewer.
- If the user is not already a reviewer, assigns them as a reviewer.
- If the user is already a reviewer, requests a new review from them (resets their review state and sends notifications).
- The -lite and -standard options apply only when you request a review from @GitLabDuo.
  Without an option, GitLab Duo uses the default review level for the project.
- The -standard option is available only when
  [experiment and beta features](by-subject/gitlab/user/gitlab-user-duo-agent-platform-turn-on-off.md)
  are turned on and Standard reviews are allowed for the project.
  Otherwise, the quick action fails.
- For more information, see [request a review](https://docs.gitlab.com/user/project/merge_requests/reviews/_index.md#request-a-review).
