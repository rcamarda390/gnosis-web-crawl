---
title: "GitLab quick actions"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/quick_actions
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab quick actions."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-quick-actions-2.md
---

# GitLab quick actions

> Source: https://docs.gitlab.com/user/project/quick_actions · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab quick actions.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

Quick actions provide text-based shortcuts for common actions in GitLab.
Quick actions:

- Execute common actions without using the user interface.
- Support working with issues, merge requests, epics, and commits.
- Run automatically when you save descriptions or comments.
- Respond to specific contexts and conditions.
- Process multiple commands when entered on separate lines.

For example, you can use quick actions to:

- Assign users.
- Add labels.
- Set due dates.
- Change status.
- Set other attributes.

Each command starts with a forward slash (/) and must be entered on a separate line.
Many quick actions accept parameters, which you can enter with quotation marks (") or specific formatting.

## Parameters

Many quick actions require a parameter. For example, the /assign quick action
requires a username. GitLab uses [autocomplete characters](https://docs.gitlab.com/user/project/autocomplete_characters.md)
with quick actions to help users enter parameters, by providing a list of
available values.

If you manually enter a parameter, it must be enclosed in double quotation marks
("), unless it contains only these characters:

- ASCII letters
- Numbers (0-9)
- Underscore (_), hyphen (-), question mark (?), dot (.), ampersand (&), or at (@)

Parameters are case-sensitive. Autocomplete handles this, and the insertion
of quotation marks, automatically.

## Quick actions

- Epics as work items [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/468310) in GitLab 18.1.
- /cc quick action [removed](https://gitlab.com/gitlab-org/gitlab/-/issues/369571) in GitLab 18.3.

The following quick actions are applicable to descriptions, discussions, and
threads. Some quick actions might not be available to all subscription tiers.

## add_child

Add one or more items as child items.

Availability:

- Epic (add issues, tasks, objectives, or key results)
- Issue (add tasks, objectives, or key results)
- Objective (add objectives or key results)

Parameters:

- <item>: The item to add as a child. The value should be in the format of #item, group/project#item, or a URL to the item.
  Multiple work items can be added as child items at the same time.

Examples:

- Add a single child item:

  ```plaintext
  /add_child #123
  ```

- Add multiple child items:

  ```plaintext
  /add_child #123 #456 group/project#789
  ```

- Add a child item using a URL:

  ```plaintext
  /add_child https://gitlab.com/group/project/-/work_items/123
  ```

## add_contacts

Add one or more active CRM contacts.

Availability:

- Issue

Parameters:

- [contact:email1@example.com]: One or more contact emails in the format contact:email@example.com.

Examples:

- Add a single contact:

  ```plaintext
  /add_contacts [contact:alex@example.com]
  ```

- Add multiple contacts:

  ```plaintext
  /add_contacts [contact:alex@example.com] [contact:sam@example.com]
  ```

Additional details:

- For more information, see [CRM contacts](by-subject/gitlab/user/gitlab-user-crm.md).

## add_email

- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/350460) in GitLab 18.10. Feature flag issue_email_participants removed.
- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/266746) in GitLab 19.6 for tasks.

Add up to six email participants.

Availability:

- Incident
- Issue
- Task
- Ticket

Parameters:

- email1 email2: One or more email addresses, separated by spaces.

Examples:

- Add a single email participant:

  ```plaintext
  /add_email alex@example.com
  ```

- Add multiple email participants:

  ```plaintext
  /add_email alex@example.com sam@example.com
  ```

Additional details:

- Not supported in [issue templates](by-subject/gitlab/user/gitlab-user-project-description-templates.md).
- For more information, see [email participants](https://docs.gitlab.com/user/project/service_desk/external_participants.md).

## approve

Approve the merge request.

Availability:

- Merge request

Examples:

- Approve a merge request:

  ```plaintext
  /approve
  ```

Additional details:

- To unapprove a merge request, use /unapprove.
