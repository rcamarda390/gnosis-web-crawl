---
title: "Customer relations management (CRM): View work items linked to an organization"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/crm
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Customer relations management (CRM): View work items linked to an organization."
relates_to: ["gitlab-user-crm", "gitlab-user-crm-2"]
---

# Customer relations management (CRM)

> Source: https://docs.gitlab.com/user/crm · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Customer relations management (CRM): View work items linked to an organization.

## View work items linked to an organization

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the group.

To view an organization's work items:

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Plan** > **Customer relations**.
1. In the upper right, select **Organizations**.
1. Next to the organization whose work items you wish to view, select **View work items** ({{< icon name="work-items" >}}).

## View contacts linked to a work item

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the group.

You can view contacts associated with a work item in the right sidebar.

To view a contact's details, hover over the contact's name.

You can also view work item contacts using the
[GraphQL](../../api/graphql/reference/_index.md#mutationcustomerrelationsorganizationcreate)
API.

## Add contacts to a work item

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the group.

To add [active](#change-the-state-of-a-contact) contacts to a work item use the [`/add_contacts` quick action](../project/quick_actions.md#add_contacts) with `[contact:address@example.com]`.

You can also add, remove, or replace work item contacts using the
[GraphQL](../../api/graphql/reference/_index.md#mutationissuesetcrmcontacts)
API.

## Remove contacts from a work item

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the group.

To remove contacts from a work item use the [`/remove_contacts` quick action](../project/quick_actions.md#remove_contacts) with `[contact:address@example.com]`.

You can also add, remove, or replace work item contacts using the
[GraphQL](../../api/graphql/reference/_index.md#mutationissuesetcrmcontacts)
API.

## Autocomplete contacts

When you use the `/add_contacts` quick action, follow it with `[contact:` and an autocomplete list with the [active](#change-the-state-of-a-contact) contacts appears:

```plaintext
/add_contacts [contact:
```

When you use the `/remove_contacts` quick action, follow it with `[contact:` and an autocomplete list with the contacts added to the work item appears:

```plaintext
/remove_contacts [contact:
```

## Moving objects with CRM entries

When you move a work item or project, the outcome depends on the parent group contact source:

- If the source matches, work items retain their contacts.
- If the source changes, work items lose their contacts.

When you move a group with a [contact source configured](#configure-the-contact-source)
or its contact source remains unchanged, work items retain their contacts.

When you move a group and its contact source changes:

- All unique contacts and organizations are migrated to the new top-level group.
- Contacts that already exist (by email address) are deemed duplicates and deleted.
- Organizations that already exist (by name) are deemed duplicates and deleted.
- All work items retain their contacts or are updated to point at contacts with the same email address.

If you do not have permission to create contacts and organizations in the new
top-level group, the group transfer fails.
