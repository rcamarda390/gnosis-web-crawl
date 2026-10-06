---
title: "GitLab quick actions: `zoom`"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/quick_actions
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab quick actions: `zoom`."
relates_to: ["gitlab-user-project-quick-actions", "gitlab-user-project-quick-actions-11"]
---

# GitLab quick actions

> Source: https://docs.gitlab.com/user/project/quick_actions · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab quick actions: `zoom`.

## `zoom`

Add a Zoom meeting to an issue or incident.

Availability:

- Incident
- Issue

Parameters:

- `<Zoom URL>`: The URL of the Zoom meeting.

Examples:

- Add a Zoom meeting:

  ```plaintext
  /zoom https://zoom.us/j/123456789
  ```

Additional details:

- Users on GitLab Premium can add a short description when [adding a Zoom link to an incident](../../operations/incident_management/linked_resources.md#link-zoom-meetings-from-an-incident).
- To remove the Zoom meeting, use [`/remove_zoom`](#remove_zoom).

## Commit comments

You can use quick actions when commenting on individual commits. These quick actions work only in
commit comment threads, not in commit messages or other GitLab contexts.

To use quick actions in commit comments:

1. Go to a commit page by selecting a commit from the commits list, merge request,
   or other commit links.
1. In the comment form at the bottom of the commit page, enter your quick action.
1. Select **Comment**.

The following quick actions are applicable for commit comments:

### `tag`

Create a Git tag pointing to the commented commit.

Parameters:

- `v1.2.3`: The tag name.
- `<message>`: Optional. A message for the tag.

Examples:

- Create a tag with a message:

  ```plaintext
  Ready for release after security fix.
  /tag v2.1.1 Security patch release
  ```

  This comment creates a Git tag named `v2.1.1` pointing to the commit, with the
  message "Security patch release".

Additional details:

- Tag creation is rate limited for each project, with a default of 100 requests every 30 minutes.
  An administrator can change the limit with the `tags_create_limit` [application setting](../../api/settings.md#available-settings).
- The limit is shared between the [REST API](../../api/tags.md#create-a-new-tag), the GraphQL `tagCreate` mutation, tag creation in the UI, and this quick action.
- If you exceed the limit, your comment is still added, but the tag is not created.

## Troubleshooting

### Quick action isn't executed

If you run a quick action, but nothing happens, check if the quick action appears in the autocomplete
box as you type it.
If it doesn't, it's possible that:

- The feature related to the quick action isn't available to you based on your subscription tier or
  user role for the group or project.
- A required condition for the quick action isn't met.
  For example, you're running `/unlabel` on an issue without any labels.
