---
title: "Work items: Link work items manually"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/work_items
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Work items: Link work items manually."
relates_to:
  - by-subject/gitlab/user/gitlab-user-work-items.md
  - by-subject/gitlab/user/gitlab-user-work-items-3.md
---

# Work items

> Source: https://docs.gitlab.com/user/work_items · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Work items: Link work items manually.

## Link work items manually

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/238648) in GitLab 19.1 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named explicit_mr_work_item_relations. Disabled by default.
- [Enabled on GitLab.com, GitLab Self-Managed, and GitLab Dedicated](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/256281) in GitLab 19.5.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/263133) in GitLab 19.6. Feature flag explicit_mr_work_item_relations removed.

You can also link work items to a merge request without editing the merge request description.
Work items you link this way appear in the or group, and the merge request
appears in each linked work item's section.

Prerequisites:

- You must have at least the Developer role for the project.

To link an existing work item to a merge request:

1. On the merge request page, in the right sidebar, in the section,
   select .
1. In the dialog, from the dropdown list, select
    or.
1. In the search field, search for the work item, or enter its URL or reference ID,
   then select it.
1. Select.

To create a work item and link it to a merge request:

1. On the merge request page, in the right sidebar, in the section,
   select .
1. In the dialog, from the dropdown list, select
    or.
1. Select.
1. From the dropdown list, select a project.
1. From the dropdown list, select a work item type.
1. Complete the fields.
1. Select Create for the type you selected, for example Create issue.

To remove a link:

1. On the merge request page, in the right sidebar, in the section, next to the
   work item, select .

You cannot remove work items that a closing pattern or a mention in the merge request description
added.

To link a work item from another project, enter its URL or its full reference, such as
group/project#123.

## Related topics

- [Linked items](https://docs.gitlab.com/user/linked_items.md)
- [Issue boards](https://docs.gitlab.com/project/issue_board.md)
- [Labels](by-subject/gitlab/user/gitlab-user-project-labels.md)
- [Iterations](by-subject/gitlab/user/gitlab-user-group-iterations.md)
- [Milestones](by-subject/gitlab/user/gitlab-user-project-milestones.md)
- [Custom fields](https://docs.gitlab.com/user/custom_fields.md)
- [Configurable work item types](https://docs.gitlab.com/user/configurable_work_item_types.md)
- [Workplan](https://docs.gitlab.com/user/workplan.md)
