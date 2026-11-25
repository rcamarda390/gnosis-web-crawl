---
title: "Create a secure connection to MongoDB Atlas: Create an Atlas admins group"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/create-a-secure-connection-to-mongodb-atlas.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Create a secure connection to MongoDB Atlas: Create an Atlas admins group."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-create-a-secure-connection-to-mongodb-atlas.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-create-a-secure-connection-to-mongodb-atlas-3.md
---

# Create a secure connection to MongoDB Atlas

> Source: https://tailscale.com/docs/solutions/create-a-secure-connection-to-mongodb-atlas.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Create a secure connection to MongoDB Atlas: Create an Atlas admins group.

## Create an Atlas admins group

Tailscale [groups][docs-syntax-groups] let you create groups of users, which you can use in access rules (instead of listing users out explicitly). Create a group named atlas-admins so that you can add all of your Atlas admins into a single group.

1. Go to the [Visual editor](https://console.tailscale.com/admin/acls/visual) tab of the admin console.

2. Select Groups, and then select Create tag.

3. For Group name, enter atlas-admins.

4. For Members, select yourself from the dropdown list. If you have others in your tailnet that you want to administer your Atlas app connector, add them to this group also.

5. (Optional) For Note, enter any note you'd like to keep for this group.

6. Select Save group.

Now that you have the atlas-admins group, you can use it in a tag.

## Create a tag for your app connector devices

Tailscale [tags][docs-tags] let you authenticate and identify non-user devices. A tag consists of an identifier and the users and groups that can apply the tag. Create a tag:atlas-app-connector tag so that you and any other members of the atlas-admin group can apply the tag to the devices you want to use for your Atlas app connectors.

1. Go to the [Visual editor](https://console.tailscale.com/admin/acls/visual) tab of the admin console.

2. Select Tags, and then select Create tag.

3. For Tag name, enter atlas-app-connector.

4. For Tag owner, select group:atlas-admins.

5. (Optional) For Note, enter any note you'd like to keep for this tag.

6. Select Save tag.

Now that you have the tag named atlas-app-connector, you can use it to auto approve routes to your Atlas database.

## Create an auto approver for your app connector routes

Add an [autoApprovers][docs-policy-syntax-autoapprovers] rule to automatically approve specific routes for devices that have the atlas-app-connector tag. After you configure app traffic to route through an app connector, any DNS request to the configured app domains triggers route discovery.

1. Go to the [Visual editor](https://console.tailscale.com/admin/acls/visual) tab of the admin console.

2. Select Auto approvers, and then select Add route.

3. For Route, enter 0.0.0.0/0.

4. For Route is approved for, select tag:atlas-app-connector.

5. (Optional) For Note, enter any note you'd like to keep for this auto approver route.

6. Select Add route again.

7. For Route, enter ::/0.

8. For Route is approved for, select tag:atlas-app-connector.

9. (Optional) For Note, enter any note you'd like to keep for this auto approver route.

10. Select Save route auto approver.

## Provide MongoDB Atlas access to your tailnet users

Add a [grants][docs-policy-syntax-grants] rule to route Atlas traffic through the app connectors.

You must allow tailnet devices to access the routes an app connector advertises. One way to do this is to add an access control policy to your tailnet policy file that grants access to autogroup:internet (any port number) for members of the tailnet, which will also grant users access to any [exit nodes][docs-exit-nodes] in the tailnet.

1. Go to the [Visual editor](https://console.tailscale.com/admin/acls/visual) tab of the admin console.

2. Select General access rules, and then select Add rule.

3. For Source, select autogroup:member.

4. For Destination, select autogroup:internet.

5. For Destination and protocol, select All ports and protocols.

6. (Optional) For Note, enter any note you'd like to keep for this grant.

7. Select Save grant.
