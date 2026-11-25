---
title: "View as User"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/view-as-user.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use View as User."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-view-as-user-2.md
---

# View as User

> Source: https://docs.getbifrost.ai/enterprise/view-as-user.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use View as User.

> Open the dashboard as another user, read-only, in a separate tab, to check what their role, access profiles and data access scope let them see.

## Overview

View as User lets an admin open the Bifrost dashboard as a chosen user and see what that user sees. The view opens in a new browser tab and is read-only.

Your own dashboard is built from your role, your [access profiles](by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles.md) and your [data access scope](by-subject/bifrost/enterprise/bifrost-enterprise-data-access-control.md). A user with a different role sees a different set of models, logs, budgets and pages. View as User shows you that set directly, so you can answer "why can't I see X?" without a screen share or a test account.

In a view tab:

* [RBAC](by-subject/bifrost/enterprise/bifrost-enterprise-rbac.md) permissions, data access scope and /me resolve as the viewed user.
* Only GET, HEAD and OPTIONS requests are allowed. Every write is refused with 403.
* Your original tab is unchanged and keeps your own access.

> [!NOTE]
>
> View as User is available in Bifrost Enterprise from v2.4.0.

## Who can use it

Starting a view needs the Users → ViewAs permission. The ent_add_users_view_as_permission migration adds it and grants it to the Admin role only. To let another role use it, enable ViewAs on the Users resource in Governance → Roles & Permissions. See [Managing Permissions](by-subject/bifrost/enterprise/bifrost-enterprise-rbac.md).

The permission is checked on every request in a view tab, not only when the view starts. If you lose it, the next request in the view tab returns 403.

A local admin signed in with a password session can also start a view. The audit log records the actor as local-admin.

## Start a view

You can start a view from three places:

* Top bar: open the user menu, choose View as user, search by name or email, and pick the user.
* Users list: open the row menu (•••) on a user and choose View as user.
* User detail sheet: click View as user.

View as user dialog with the user search

Bifrost opens a new tab on Home as that user. The option is hidden for your own account, and inside a view tab, so you can't start a view from a view.

## What the view tab shows

The view tab shows the dashboard as the viewed user gets it:

* Pages and actions follow the user's role. Pages they can't open are hidden or show the same access message they would see.
* Data follows the user's data access scope. Logs, MCP logs, virtual keys, users and dashboards list only the records that user can see.
* Home shows the user's own usage, budgets, models and MCP servers.

To mark the tab, the center of the top bar shows a Viewing as pill with the user's name and a Read-only badge, and the browser tab title starts with Viewing as and the user's name. The user menu shows Close view in place of Sign out.

Top bar in a view tab with the Viewing as pill, Read-only badge and Close view button

The view belongs to that tab only. Opening another tab, or returning to your original one, gives you your own session.

> [!TIP]
>
> Keep both tabs open while you debug. Change the setting in your own tab, then reload the view tab to check the result from the user's side.

## End a view

Click Close view in the pill, or choose Close view from the user menu, or close the tab. Nothing is stored on the server, so there is nothing else to undo. If the browser doesn't allow the tab to close itself, it returns to your own Home page.
