---
title: "SSO using OIDC: Step 4: Enable the Admin SDK and set up domain-wide delegation (optional)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-google-workspace/oidc.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use SSO using OIDC: Step 4: Enable the Admin SDK and set up domain-wide delegation (optional)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-google-workspace-oidc.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-google-workspace-oidc-3.md
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-google-workspace/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use SSO using OIDC: Step 4: Enable the Admin SDK and set up domain-wide delegation (optional).

## Step 4: Enable the Admin SDK and set up domain-wide delegation (optional)

> [!NOTE]
>
> Required only if you created a service account in Step 3.

1. Enable the Admin SDK API

Go to APIs & Services → Library, search for Admin SDK API, and click Enable.

2. Configure domain-wide delegation

In the [Google Admin Console](https://admin.google.com), go to Security → Access and data control → API controls → Manage Domain Wide Delegation.

Google Admin Console Domain-Wide Delegation page with Add new entry button

Domain-wide delegation - authorize the service account to call the Directory API on behalf of an admin user.

Click Add new and enter:

* Client ID: the service account Unique ID from Step 3
* OAuth scopes (copy all three, comma-separated):

```
https://www.googleapis.com/auth/admin.directory.user.readonly,
https://www.googleapis.com/auth/admin.directory.group.readonly,
https://www.googleapis.com/auth/admin.directory.group.member.readonly
```

Click Authorize.

> [!NOTE]
>
> Domain-wide delegation requires impersonating an admin user. Choose an admin email that will persist (e.g. a dedicated sso-admin@company.com) - Bifrost uses this as the Admin Email in Step 5.

## Step 5: Configure Bifrost

1. Open User Provisioning and choose Google Workspace

In your Bifrost dashboard, go to Governance → User Provisioning.

Select Google Workspace as the identity provider and click Next.

2. Fill in the provider configuration

Bifrost Provider Configuration form for Google Workspace showing Domain, Client ID, Client Secret, and service account fields

Provider Configuration - enter your Google OAuth credentials and optional service account details.

| Field | Value |
| - | - |
| Domain | Your Google Workspace primary domain (e.g. company.com) |
| Client ID | OAuth Client ID from Step 2 |
| Client Secret | OAuth Client Secret from Step 2 |
| Audience | Optional override - defaults to Client ID |
| Admin Email | Admin user to impersonate for Directory API (Step 4) |
| Service Account Source | Paste JSON / Environment variable / File path |

Click Verify & Next to confirm the connection.

3. Discover claims

On the Attribute Mapping screen, click Discover Claims.

Bifrost opens a sign-in popup - no session is created.

Once you authenticate, it returns the exact claims your Google tenant is sending in the JWT.

Use this to confirm which attributes (e.g. hd for hosted domain, email, groups) are present before building your mappings.

4. Set up attribute mappings

Use the sections below the claim list to map Google claim values to Bifrost roles, teams, and business units.

Attribute-to-Role Mappings

Map a claim value to a Bifrost role. All matching rules are evaluated. If several rules match, Bifrost picks one using your chosen resolution strategy:

* The role with the most permissions (default)
* The first matching role, by list order (drag rows to set priority)

If no rule matches, no role is assigned and login is denied.

Attribute-to-Team Mappings

Map a claim value to a Bifrost team. All matching rules apply.
