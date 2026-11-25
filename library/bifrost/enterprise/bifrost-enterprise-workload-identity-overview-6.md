---
title: "Workload Identity: Set up a token source (cont. 8)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/workload-identity/overview.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Workload Identity: Set up a token source (cont. 8)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-workload-identity-overview.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-workload-identity-overview-5.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-workload-identity-overview-7.md
---

# Workload Identity

> Source: https://docs.getbifrost.ai/enterprise/workload-identity/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Workload Identity: Set up a token source (cont. 8).

## Set up a token source (cont. 8)

> For a managed identity, the object ID is its principal ID (az identity show --name <identity> --resource-group <rg> --query principalId -o tsv). For an app registration, it is the object ID of its service principal under Enterprise applications (az ad sp show --id <app client ID> --query id -o tsv), not the app registration's own object ID.
>
> 4. Call Bifrost from the workload
>
> The workload requests a token for the scope Bifrost shows in the provider's Workload identity section: your App ID URI plus /.default. The examples assume api://bifrost/.default. The workload must sign in as itself, the managed identity or app you mapped; a token a person gets after a normal sign-in carries that person's identity and goes through the normal sign-in path instead.
>
> ```bash theme={null}
> # Sign in as the workload, not as yourself. On an Azure resource with a managed
> # identity; add --client-id <managed identity client ID> for a user-assigned one.
> az login --identity --allow-no-subscriptions
>
> TOKEN=$(az account get-access-token --scope api://bifrost/.default --query accessToken -o tsv)
> curl https://bifrost.example.com/v1/chat/completions \
>   -H "Authorization: Bearer $TOKEN" -H "Content-Type: application/json" \
>   -d '{"model": "openai/gpt-4o-mini", "messages": [{"role": "user", "content": "ping"}]}'
> ```
>
> An app registration with a federated credential signs in with az login --service-principal --username <app client ID> --tenant <tenant ID> --federated-token "$(cat "$AZURE_FEDERATED_TOKEN_FILE")" --allow-no-subscriptions instead.
>
> Troubleshooting
>
> > [accordion] 401 invalid workload identity token
> >

## Set up a token source (cont. 9)

> > The token is expired, was issued for another app, or is valid for over 24 hours. Check that the scope is the Bifrost app's App ID URI or client ID with /.default. If the app registration issues v1 tokens (accessTokenAcceptedVersion unset or 1), the token's audience is the App ID URI: Bifrost accepts api://<client ID> on its own, and any other App ID URI once it is set in Bifrost's Entra SSO settings.
>
> > [accordion] 403 not connected to a Bifrost service account
> >
> > The message includes the token's object ID. Map it to a service account.
>
> > [accordion] Entra refuses the token request with AADSTS501051
> >
> > The workload isn't assigned to the Bifrost app. Assign it an app role, as above. Don't turn Assignment required off to get around this: that also lets every person in your tenant sign in to Bifrost through SSO.
>
> > [accordion] The workload isn't in the Entra search
> >
> > Without a search, Bifrost lists managed identities and apps registered in your tenant; search by name to find others, or paste the object ID. The list needs the app registration's Application.Read.All permission.
>
> > [accordion] The token runs as a person, or is refused as one
> >
> > It was requested after a person's sign-in, such as a plain az login. Sign in as the managed identity or app instead. A person's SSO is unaffected: workload identity only takes app-only tokens, and a person's token always carries the scp claim.
