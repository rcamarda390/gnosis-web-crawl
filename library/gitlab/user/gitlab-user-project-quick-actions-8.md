---
title: "GitLab quick actions: reassign_reviewer"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/quick_actions
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab quick actions: reassign_reviewer."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-quick-actions.md
  - by-subject/gitlab/user/gitlab-user-project-quick-actions-7.md
  - by-subject/gitlab/user/gitlab-user-project-quick-actions-9.md
---

# GitLab quick actions

> Source: https://docs.gitlab.com/user/project/quick_actions · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab quick actions: reassign_reviewer.

## reassign_reviewer

Replace current reviewers with those specified.

Availability:

- Merge request

Parameters:

- @user1 @user2: One or more usernames to assign as reviewers. Usernames must be prefixed with @.

Examples:

- Reassign to a single reviewer:

  ```plaintext
  /reassign_reviewer @alex
  ```

- Reassign to multiple reviewers:

  ```plaintext
  /reassign_reviewer @alex @sam
  ```

Additional details:

- To assign reviewers without replacing the previous ones, use /assign_reviewer.
- To remove reviewers, use /unassign_reviewer.

## rebase

Rebase the source branch on the latest commit of the target branch. If there are conflicts, nothing happens.

Availability:

- Merge request

Examples:

- Rebase the merge request:

  ```plaintext
  /rebase
  ```

Additional details:

- For help, see [troubleshooting Git](https://docs.gitlab.com/topics/git/troubleshooting_git.md).

## relabel

Replace current labels with those specified.

Availability:

- Epic
- Incident
- Issue
- Merge request
- Task
- Objective
- Key Result

Parameters:

- ~label1 ~label2: One or more label names. Label names can also start without a tilde (~), but mixed syntax is not supported.

Examples:

- Replace with a single label:

  ```plaintext
  /relabel ~bug
  ```

- Replace with multiple labels:

  ```plaintext
  /relabel ~bug ~"high priority"
  ```

Additional details:

- Labels with a space in the name must be in double quotation marks.
- To add labels without replacing the previous ones, use /label.
- To remove labels, use /unlabel.

## relate

Mark items as related.

Availability:

- Epic
- Incident
- Issue

Parameters:

- <item1> <item2>: One or more items to relate. The value should be in the format of #item, group/project#item, or the full URL.

Examples:

- Relate to a single item:

  ```plaintext
  /relate #123
  ```

- Relate to multiple items:

  ```plaintext
  /relate #123 group/project#456
  ```

Additional details:

- To remove the relationship, use /unlink.
- To mark the items as one blocking another, use /blocked_by or /blocks.

## remove_child

Remove an item as a child item.

Availability:

- Epic
- Issue
- Objective

Parameters:

- <item>: The item to remove as a child. The value should be in the format of #item, group/project#item, or a URL to the item.

Examples:

- Remove a child item:

  ```plaintext
  /remove_child #123
  ```

- Remove a child item using a URL:

  ```plaintext
  /remove_child https://gitlab.com/group/project/-/work_items/123
  ```

## remove_contacts

Remove one or more CRM contacts.

Availability:

- Issue

Parameters:

- [contact:email1@example.com]: One or more contact emails in the format contact:email@example.com.

Examples:

- Remove a single contact:

  ```plaintext
  /remove_contacts [contact:alex@example.com]
  ```

- Remove multiple contacts:

  ```plaintext
  /remove_contacts [contact:alex@example.com] [contact:sam@example.com]
  ```

Additional details:

- For more information, see [CRM contacts](by-subject/gitlab/user/gitlab-user-crm.md).

## remove_due_date

Remove the due date.

Availability:

- Epic
- Incident
- Issue
- Task
- Key Result

Examples:

- Remove due date:

  ```plaintext
  /remove_due_date
  ```

Additional details:

- To add or replace a due date, use /due.

## remove_email

- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/350460) in GitLab 18.10. Feature flag issue_email_participants removed.
- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/266746) in GitLab 19.6 for tasks.

Remove up to six email participants.

Availability:

- Incident
- Issue
- Task
- Ticket

Parameters:

- email1 email2: One or more email addresses, separated by spaces.

Examples:

- Remove a single email participant:

  ```plaintext
  /remove_email alex@example.com
  ```

- Remove multiple email participants:

  ```plaintext
  /remove_email alex@example.com sam@example.com
  ```

Additional details:

- Not supported in issue templates, merge requests, or epics.
- For more information, see [email participants](https://docs.gitlab.com/user/project/service_desk/external_participants.md).
