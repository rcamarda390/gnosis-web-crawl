---
title: "SSO using OIDC: Step 5: Configure API permissions (optional - bulk and background sync)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-entra/oidc.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use SSO using OIDC: Step 5: Configure API permissions (optional - bulk and background sync)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-entra-oidc.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-entra-oidc-3.md
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-entra/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use SSO using OIDC: Step 5: Configure API permissions (optional - bulk and background sync).

## Step 5: Configure API permissions (optional - bulk and background sync)

> [!NOTE]
>
> This step is only required if you plan to use bulk user sync (importing users via the User Provisioning page) or background sync. For OIDC login alone, skip this step - role and team mappings are evaluated from the JWT at login time.

1. Add the required permissions

In your app registration, go to API permissions and click Add a permission → Microsoft Graph.

Add the following Delegated permissions:

* openid, profile, email, offline_access, User.Read

Add the following Application permissions:

* User.Read.All, GroupMember.Read.All, Group.Read.All
* Application.Read.All - needed to read the app role catalog during bulk sync
* AppRoleAssignment.ReadWrite.All - needed to read each user's app role assignments

Entra API permissions page showing all configured Delegated and Application permissions for Microsoft Graph

API permissions - Delegated and Application permissions granted with admin consent.

> [!WARNING]
>
> Permission type matters: openid, profile, email, offline_access, and User.Read must be Delegated, while the remaining five must be Application. The same name can appear under both types - adding the wrong one will cause failures even though the permission appears granted.

2. Grant admin consent

Click Grant admin consent for \[Your Organization].

Without admin consent, Application permissions are not effective even though they appear in the list.

## Step 6: Configure token claims

1. Add a groups claim

> [!NOTE]
>
> If you prefer to configure claims via the App Manifest JSON in Step 7, you can skip this step - the manifest overrides UI-based token configuration.

In your app registration, go to Token configuration and click Add groups claim.

Select Security groups or Groups assigned to the application, enable ID and Access token types, and click Add.

Token configuration page showing the groups claim configured for ID, Access, and SAML tokens

Token configuration - groups claim added for ID and Access tokens.

> [!NOTE]
>
> If you configure claims via the Manifest editor instead, also set "requestedAccessTokenVersion": 2 (or "accessTokenAcceptedVersion": 2 for legacy registrations) and "groupMembershipClaims": "ApplicationGroup" to restrict the groups claim to only app-assigned groups.

## Step 7: Enable assignment requirement

1. Open the Enterprise Application

From the Entra ID main menu, go to Enterprise applications and find Bifrost SSO.

Enterprise Applications list in Microsoft Entra showing the Bifrost SSO entry

Enterprise Applications list - select Bifrost SSO to open the enterprise application settings.

2. Set assignment requirement

Go to Properties.

Enterprise Application Properties showing Assignment required and Enabled for users to sign-in toggles

Enterprise Application Properties - set Assignment required to Yes so only assigned users can sign in.

Set Assignment required? to Yes, Enabled for users to sign-in? to Yes, and click Save.

## Step 8: Assign users and roles

1. Assign users or groups to the application

Go to Bifrost SSO → Users and groups and click Add user/group.

Select users or groups, choose the appropriate role (Admin, Developer, or Viewer), and click Assign.

Enterprise Application Users and groups page showing assigned users with their roles

Users and groups - assign each user or group with a role. A missing role causes the roles claim to be omitted from the token.

> [!TIP]
>
> Assign roles to groups for easier management. All users in a group inherit the assigned role. The group itself must appear in Users and groups with a role selected - adding users to an unassigned group does not propagate roles.
