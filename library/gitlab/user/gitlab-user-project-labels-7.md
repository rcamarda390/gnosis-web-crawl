---
title: "Labels: Audit events for labels"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/labels
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Labels: Audit events for labels."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-labels.md
  - by-subject/gitlab/user/gitlab-user-project-labels-6.md
---

# Labels

> Source: https://docs.gitlab.com/user/project/labels · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Labels: Audit events for labels.

## Audit events for labels

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

> - [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/415036) in GitLab 18.11.

GitLab records [audit events](https://docs.gitlab.com/user/compliance/audit_event_types.md) when you create,
update, or delete project and group labels. Use these events to track label changes
for debugging or compliance purposes.

The following label actions generate audit events:

- label_created: A project or group label is created.
- label_updated: A project or group label is updated. When the title changes,
  the audit message includes the old and new title
  (for example, Changed label title from Foo to Bar).
  For other field changes, the message is generic
  (for example, Updated label Foo).
- label_deleted: A project or group label is deleted.

> [!note]
> Labels that GitLab creates automatically, for example during Jira imports, do not
> generate audit events. Only labels created through direct user action are audited.

## Related topics

- Tutorials:
  - [Set up a single project for issue triage](https://docs.gitlab.com/tutorials/issue_triage/_index.md)
  - [Set up issue boards for team hand-off](https://docs.gitlab.com/tutorials/boards_for_teams/_index.md)
- [Labels administration](https://docs.gitlab.com/administration/labels.md)
