---
title: "Customer relations management (CRM): Contacts"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/crm
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Customer relations management (CRM): Contacts."
relates_to: ["gitlab-user-crm", "gitlab-user-crm-3"]
---

# Customer relations management (CRM)

> Source: https://docs.gitlab.com/user/crm · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Customer relations management (CRM): Contacts.

## Contacts

### View contacts linked to a group

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the group.

To view a group's contacts:

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Plan** > **Customer relations**.

### Create a contact

Prerequisites:

- You must have the Developer, Maintainer, or Owner role for the group.

To create a contact:

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Plan** > **Customer relations**.
1. Select **New contact**.
1. Complete all required fields.
1. Select **Create new contact**.

You can also [create](../../api/graphql/reference/_index.md#mutationcustomerrelationscontactcreate)
contacts using the GraphQL API.

### Edit a contact

Prerequisites:

- You must have the Developer, Maintainer, or Owner role for the group.

To edit an existing contact:

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Plan** > **Customer relations**.
1. Next to the contact you wish to edit, select **Edit** ({{< icon name="pencil" >}}).
1. Edit the required fields.
1. Select **Save changes**.

You can also [edit](../../api/graphql/reference/_index.md#mutationcustomerrelationscontactupdate)
contacts using the GraphQL API.

#### Change the state of a contact

Each contact can be in one of two states:

- **Active**: contacts in this state can be added to a work item.
- **Inactive**: contacts in this state cannot be added to a work item.

To change the state of a contact:

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Plan** > **Customer relations**.
1. Next to the contact you wish to edit, select **Edit** ({{< icon name="pencil" >}}).
1. Select or clear the **Active** checkbox.
1. Select **Save changes**.

## Organizations

### View organizations

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the group.

To view a group's organizations:

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Plan** > **Customer relations**.
1. In the upper right, select **Organizations**.

### Create an organization

Prerequisites:

- You must have the Developer, Maintainer, or Owner role for the group.

To create an organization:

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Plan** > **Customer relations**.
1. In the upper right, select **Organizations**.
1. Select **New organization**.
1. Complete all required fields.
1. Select **Create new organization**.

You can also [create](../../api/graphql/reference/_index.md#mutationcustomerrelationsorganizationcreate)
organizations using the GraphQL API.

### Edit an organization

Prerequisites:

- You must have the Developer, Maintainer, or Owner role for the group.

To edit an existing organization:

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Plan** > **Customer relations**.
1. In the upper right, select **Organizations**.
1. Next to the organization you wish to edit, select **Edit** ({{< icon name="pencil" >}}).
1. Edit the required fields.
1. Select **Save changes**.

You can also [edit](../../api/graphql/reference/_index.md#mutationcustomerrelationsorganizationupdate)
organizations using the GraphQL API.

## Tickets

If you use [Service Desk](../project/service_desk/_index.md) and create tickets from emails,
tickets are linked to contacts matching the email addresses in the sender and CC of the email.

## View work items linked to a contact

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the group.

To view a contact's work items, select a contact from the work item sidebar, or:

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Plan** > **Customer relations**.
1. Next to the contact whose work items you wish to view, select **View work items** ({{< icon name="work-items" >}}).
