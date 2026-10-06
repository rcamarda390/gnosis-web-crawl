---
title: "Labels: Audit events for labels"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/labels
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Labels: Audit events for labels."
relates_to: ["gitlab-user-project-labels", "gitlab-user-project-labels-6"]
---

# Labels

> Source: https://docs.gitlab.com/user/project/labels · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Labels: Audit events for labels.

## Audit events for labels

{{< details >}}

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

> - [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/415036) in GitLab 18.11.

GitLab records [audit events](../compliance/audit_event_types.md) when you create,
update, or delete project and group labels. Use these events to track label changes
for debugging or compliance purposes.

The following label actions generate audit events:

- `label_created`: A project or group label is created.
- `label_updated`: A project or group label is updated. When the title changes,
  the audit message includes the old and new title
  (for example, `Changed label title from Foo to Bar`).
  For other field changes, the message is generic
  (for example, `Updated label Foo`).
- `label_deleted`: A project or group label is deleted.

> [!note]
> Labels that GitLab creates automatically, for example during Jira imports, do not
> generate audit events. Only labels created through direct user action are audited.

## Related topics

- Tutorials:
  - [Set up a single project for issue triage](../../tutorials/issue_triage/_index.md)
  - [Set up issue boards for team hand-off](../../tutorials/boards_for_teams/_index.md)
- [Labels administration](../../administration/labels.md)
