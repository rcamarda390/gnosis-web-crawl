---
title: "Work items: Link work items manually"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/work_items
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Work items: Link work items manually."
relates_to: ["gitlab-user-work-items", "gitlab-user-work-items-3"]
---

# Work items

> Source: https://docs.gitlab.com/user/work_items · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Work items: Link work items manually.

## Link work items manually

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/238648) in GitLab 19.1 [with a feature flag](../../administration/feature_flags/_index.md) named `explicit_mr_work_item_relations`. Disabled by default.
- [Enabled on GitLab.com, GitLab Self-Managed, and GitLab Dedicated](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/256281) in GitLab 19.5.

{{< /history >}}

> [!flag]
> The availability of this feature is controlled by a feature flag.
> For more information, see the history.

You can also link work items to a merge request without editing the merge request description.
Work items you link this way appear in the **Closing** or **Related** group, and the merge request
appears in each linked work item's **Development** section.

Prerequisites:

- You must have at least the Developer role for the project.

To link an existing work item to a merge request:

1. On the merge request page, in the right sidebar, in the **Work items** section,
   select **Add a work item** ({{< icon name="plus" >}}).
1. In the **Link work item** dialog, from the **Relationship** dropdown list, select
   **Closes** or **Relates to**.
1. In the search field, search for the work item, or enter its URL or reference ID,
   then select it.
1. Select **Add**.

To create a work item and link it to a merge request:

1. On the merge request page, in the right sidebar, in the **Work items** section,
   select **Add a work item** ({{< icon name="plus" >}}).
1. In the **Link work item** dialog, from the **Relationship** dropdown list, select
   **Closes** or **Relates to**.
1. Select **Create new item**.
1. From the **Project** dropdown list, select a project.
1. From the **Type** dropdown list, select a work item type.
1. Complete the fields.
1. Select **Create** for the type you selected, for example **Create issue**.

To remove a link:

## Link work items manually (cont. 1)

1. On the merge request page, in the right sidebar, in the **Work items** section, next to the
   work item, select **Remove** ({{< icon name="close" >}}).

You cannot remove work items that a closing pattern or a mention in the merge request description
added.

To link a work item from another project, enter its URL or its full reference, such as
`group/project#123`.

## Related topics

- [Linked issues](../project/issues/related_issues.md)
- [Linked epics](../group/epics/linked_epics.md)
- [Issue boards](../project/issue_board.md)
- [Labels](../project/labels.md)
- [Iterations](../group/iterations/_index.md)
- [Milestones](../project/milestones/_index.md)
- [Custom fields](custom_fields.md)
- [Configurable work item types](configurable_work_item_types.md)
- [Workplan](workplan.md)
