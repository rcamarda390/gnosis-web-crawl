---
title: "Workload Identity: Set up a token source (cont. 6)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/workload-identity/overview.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Workload Identity: Set up a token source (cont. 6)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-workload-identity-overview.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-workload-identity-overview-4.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-workload-identity-overview-6.md
---

# Workload Identity

> Source: https://docs.getbifrost.ai/enterprise/workload-identity/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Workload Identity: Set up a token source (cont. 6).

## Set up a token source (cont. 6)

> [tab] Azure Workload Identity Federation
>
> With Azure workload identity federation, a workload calls Bifrost with an app-only access token that Microsoft Entra issues for the Bifrost SSO app registration. This covers AKS services using Azure workload identity, Azure VMs and Functions with a managed identity, and Azure DevOps or GitHub pipelines that sign in to Entra with federated credentials. The token's oid, the object ID of the workload's service principal, is what you map. There is no issuer to add: Bifrost already trusts your Entra tenant through SSO.
>
> > [card] [Prerequisite: Microsoft Entra SSO](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-entra-oidc.md)
> >
> > Azure workload identity federation reuses your Entra SSO configuration: the same tenant and app registration. Set up Entra SSO first.
>
> * Entra must be your SSO provider, with a single tenant. Multi-tenant (common) configurations are not supported.
> * To pick workloads from Entra in the dashboard, grant the app registration the Application.Read.All Graph application permission, as in Step 5 of the [Entra SSO setup](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-entra-oidc.md). Without it, paste object IDs instead.
>
> Once Entra SSO is set up, the provider's Workload identity section shows that Azure workload identity federation is available, and the scope workloads request tokens for.
>
> 1. Expose the Bifrost app to applications
>
> Workloads request a token for the Bifrost app registration, so it needs an identifier. In the Entra admin center, open App registrations, select the Bifrost SSO app, and under Expose an API set the Application ID URI. Entra suggests api://<client ID>, which Bifrost accepts as is. If you choose another, such as api://bifrost, enter the same value as App ID URI in Bifrost's Entra SSO settings.
>
> 2. Assign the workload to the Bifrost app
>

## Set up a token source (cont. 7)

> The [Entra SSO setup](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-entra-oidc.md) turns on Assignment required, so Entra issues a token for Bifrost only to people and apps assigned to it. A workload is assigned through an app role:
>
> 1. In the Bifrost app registration, open App roles and create a role with Allowed member types set to Applications, for example with the value Bifrost.Workload.
> 2. Assign that role to the workload's service principal. Managed identities can't be assigned in the portal, so use Microsoft Graph:
>
> ```bash theme={null}
> BIFROST_SP=$(az ad sp show --id <Bifrost client ID> --query id -o tsv)
> ROLE_ID=$(az ad sp show --id <Bifrost client ID> --query "appRoles[?value=='Bifrost.Workload'].id" -o tsv)
> az rest --method POST \
>   --uri "https://graph.microsoft.com/v1.0/servicePrincipals/<workload object ID>/appRoleAssignments" \
>   --body "{\"principalId\": \"<workload object ID>\", \"resourceId\": \"$BIFROST_SP\", \"appRoleId\": \"$ROLE_ID\"}"
> ```
>
> Without the assignment, Entra refuses the workload's token request with AADSTS501051.
>
> 3. Map the workload to a service account
>
> Add a workload identity with Azure workload identity federation. Under Workload, search Entra for the managed identity or app by name, or select Enter an object ID instead and paste its service principal's object ID. Use the object ID, not the application (client) ID: Bifrost refuses a client ID and names the object ID to use.
>
> Add workload identity form with Token from set to Azure workload identity federation, an object ID entered under Workload and the name AKS payments-api
>
> Mapping a managed identity by its object ID.
>
