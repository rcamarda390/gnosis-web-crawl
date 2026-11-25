---
title: "SSO using OIDC: Optional next steps"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-entra/oidc.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use SSO using OIDC: Optional next steps."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-entra-oidc.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-entra-oidc-3.md
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-entra/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use SSO using OIDC: Optional next steps.

## Optional next steps

Sync users and groups in real time - OIDC alone provisions users on first login. To keep Bifrost in sync with Entra as users are created, deactivated, or moved between groups, set up [SCIM with Entra](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-entra-scim.md).

## Set up workload identity (optional)

With Entra SSO in place, AKS services, Azure VMs and Functions, and pipelines with federated credentials can call Bifrost with their own Entra token instead of a stored virtual key, and run as a Bifrost service account. This is Azure workload identity federation, and it reuses the app registration you just set up: you expose it with an Application ID URI, assign workloads an app role, and map each workload to a service account.

Workload identity section of the Entra provider configuration, showing Azure workload identity federation and additional trusted issuers

After Entra SSO is set up, the provider's Workload identity section shows Azure workload identity federation as available.

> [card] [Workload Identity](by-subject/bifrost/enterprise/bifrost-enterprise-workload-identity-overview.md)
>
> Set up Azure workload identity federation, or trust AWS roles, GitHub Actions, Okta machine clients and other issuers alongside Entra.

## Troubleshooting

User is not redirected to Microsoft login - verify the provider is enabled in Bifrost and the server was restarted after saving. Check that the Tenant ID and Client ID are correct.

AADSTS50011: The reply URL does not match - verify both redirect URIs in Authentication (Step 1) exactly match your Bifrost URLs. Check for trailing slashes or http vs https mismatches.

AADSTS7000215: Invalid client secret - regenerate the client secret in Azure and ensure you are copying the secret Value, not the secret ID. Check for leading/trailing whitespace.

Claim "roles" is not present in the token - the user signed in but Entra did not emit a roles claim. Common causes:

* User isn't assigned a role at the Enterprise Application level - edit the assignment in Step 9 and select a role
* Role assignment is via a group that isn't itself assigned to the app - the group must appear in Users and groups with a role selected
* Optional roles claim is missing from the manifest - confirm Step 6 includes roles under optionalClaims.idToken (see the Note at the bottom of Step 6)
* Sign out and back in to clear the cached token

Bulk user sync assigns Viewer instead of the mapped role - confirm the user has an app role assigned in Entra, and that Application.Read.All and AppRoleAssignment.ReadWrite.All are granted with admin consent (Step 5). Server logs will contain [ENTRA-ROLES] failed to fetch app role catalog: ... 403 if the permission is missing.

Token validation errors - ensure the Tenant ID matches your Azure directory, the Client ID is correct, and the app registration is in the same tenant as your users.
