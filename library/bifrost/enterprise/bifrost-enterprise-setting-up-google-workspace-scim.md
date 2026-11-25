---
title: "Setup SCIM"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-google-workspace/scim.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Setup SCIM."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-google-workspace-scim-2.md
---

# Setup SCIM

> Source: https://docs.getbifrost.ai/enterprise/setting-up-google-workspace/scim.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Setup SCIM.

> Enable real-time user and group provisioning from Google Workspace to Bifrost Enterprise.

SCIM keeps Bifrost in sync with Google Workspace in real time - new users are provisioned, deactivated accounts are suspended, and group memberships are updated without waiting for the next background sync cycle.

> [!NOTE]
>
> Complete [SSO using OIDC](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-google-workspace-oidc.md) before setting up SCIM. The Google Workspace OIDC integration provides the OAuth credentials and Directory API access that SCIM provisioning builds on.

## How Google Workspace provisioning works

Google Workspace does not natively push SCIM to external endpoints. Instead, Bifrost uses two complementary mechanisms:

| Method | Trigger | Use case |
| - | - | - |
| Directory API background sync | Every Directory sync interval (default 24 hours) | Reconciles all users, roles, and group memberships |
| OIDC session refresh | When a user's session expires | Detects deactivated users between syncs |

The Directory API sync is configured as part of the [OIDC setup](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-google-workspace-oidc.md) - no additional steps are required here if you already configured a service account.

## Step 1: Verify Directory API access is configured

1. Confirm the service account is set up

The Directory API sync requires a Google Cloud service account with domain-wide delegation, configured in Steps 3 and 4 of the [OIDC guide](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-google-workspace-oidc.md).

If you skipped that section, return to the OIDC guide and complete it before continuing.

2. Confirm the scopes are authorized

In the [Google Admin Console](https://admin.google.com), go to Security → Access and data control → API controls → Manage Domain Wide Delegation.

Verify the service account's Unique ID is listed with all three scopes:

```
https://www.googleapis.com/auth/admin.directory.user.readonly
https://www.googleapis.com/auth/admin.directory.group.readonly
https://www.googleapis.com/auth/admin.directory.group.member.readonly
```

Google Admin Console Domain-Wide Delegation page showing the service account entry with scopes

Domain-Wide Delegation - verify the service account has the three Directory API scopes authorized.
