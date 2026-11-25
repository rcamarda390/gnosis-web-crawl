---
title: "GitLab quick actions: unlink"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/quick_actions
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab quick actions: unlink."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-quick-actions.md
  - by-subject/gitlab/user/gitlab-user-project-quick-actions-11.md
---

# GitLab quick actions

> Source: https://docs.gitlab.com/user/project/quick_actions · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab quick actions: unlink.

## unlink

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/481851) in GitLab 17.8 for tasks, objectives, and key results.

Remove a link to another item.

Availability:

- Epic
- Incident
- Issue
- Merge request
- Task
- Objective
- Key Result

Parameters:

- <item>: The item to unlink. The value should be in the format of #item, group/project#item, or the full URL. For merge requests, use !merge_request, group/project!merge_request, or the merge request URL.

Examples:

- Unlink an item:

  ```plaintext
  /unlink #123
  ```

- Unlink an item using a URL:

  ```plaintext
  /unlink https://gitlab.com/group/project/-/work_items/123
  ```

- Remove a blocking relationship between merge requests:

  ```plaintext
  /unlink !456
  ```

Additional details:

- To set relationships between items, use /relate, /blocks, or /blocked_by.

## unlock

Unlock the discussions.

Availability:

- Epic
- Issue
- Merge request

Examples:

- Unlock discussions:

  ```plaintext
  /unlock
  ```

Additional details:

- To lock the discussions, use /lock.

## unsubscribe

Unsubscribe from notifications for a work item.

Availability:

- Epic
- Incident
- Issue
- Merge request
- Task
- Objective
- Key Result

Examples:

- Unsubscribe from notifications:

  ```plaintext
  /unsubscribe
  ```

Additional details:

- To subscribe to notifications, use /subscribe.

## weight

Set the weight.

Availability:

- Issue
- Task

Parameters:

- <value>: The weight value. Valid values are integers like 0, 1, or 2.

Examples:

- Set weight:

  ```plaintext
  /weight 3
  ```

## zoom

Add a Zoom meeting to an issue or incident.

Availability:

- Incident
- Issue

Parameters:

- <Zoom URL>: The URL of the Zoom meeting.

Examples:

- Add a Zoom meeting:

  ```plaintext
  /zoom https://zoom.us/j/123456789
  ```

Additional details:

- Users on GitLab Premium can add a short description when [adding a Zoom link to an incident](https://docs.gitlab.com/operations/incident_management/linked_resources.md#link-zoom-meetings-from-an-incident).
- To remove the Zoom meeting, use /remove_zoom.

## Commit comments

You can use quick actions when commenting on individual commits. These quick actions work only in
commit comment threads, not in commit messages or other GitLab contexts.

To use quick actions in commit comments:

1. Go to a commit page by selecting a commit from the commits list, merge request,
   or other commit links.
1. In the comment form at the bottom of the commit page, enter your quick action.
1. Select Comment.

The following quick actions are applicable for commit comments:

### tag

Create a Git tag pointing to the commented commit.

Parameters:

- v1.2.3: The tag name.
- <message>: Optional. A message for the tag.

Examples:

- Create a tag with a message:

  ```plaintext
  Ready for release after security fix.
  /tag v2.1.1 Security patch release
  ```

  This comment creates a Git tag named v2.1.1 pointing to the commit, with the
  message "Security patch release".

Additional details:

- Tag creation is rate limited for each project, with a default of 100 requests every 30 minutes.
  An administrator can change the limit with the tags_create_limit [application setting](https://docs.gitlab.com/api/settings.md#available-settings).
- The limit is shared between the [REST API](https://docs.gitlab.com/api/tags.md#create-a-new-tag), the GraphQL tagCreate mutation, tag creation in the UI, and this quick action.
- If you exceed the limit, your comment is still added, but the tag is not created.

## Troubleshooting

### Quick action isn't executed

If you run a quick action, but nothing happens, check if the quick action appears in the autocomplete
box as you type it.
If it doesn't, it's possible that:

- The feature related to the quick action isn't available to you based on your subscription tier or
  user role for the group or project.
- A required condition for the quick action isn't met.
  For example, you're running /unlabel on an issue without any labels.
