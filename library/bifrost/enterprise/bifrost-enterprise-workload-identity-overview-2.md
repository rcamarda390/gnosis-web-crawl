---
title: "Workload Identity: Before you start"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/workload-identity/overview.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Workload Identity: Before you start."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-workload-identity-overview.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-workload-identity-overview-3.md
---

# Workload Identity

> Source: https://docs.getbifrost.ai/enterprise/workload-identity/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Workload Identity: Before you start.

## Before you start

* Create a service account for the workload under Governance → Users, and attach an access profile that grants the models and tools it needs. A service account with no access profile is refused by governance, as for any user without one.
* Make sure you have the permissions to set up token sources and map workloads.

Workload identity turns on once at least one mapping exists. Until then, every request goes through the rest of authentication unchanged, and virtual keys keep working throughout, so you can move workloads over one at a time.

## Set up a token source

Token sources are part of your SSO provider's settings. Open Governance → User Provisioning, select the gear on the Connection card, and scroll to Workload identity at the end of Provider Configuration.

Workload identity section of the provider configuration, with the Azure workload identity federation notice and two additional trusted issuers: AWS prod and GitHub Actions

The Workload identity section of an Entra SSO provider: Azure workload identity federation on top, then the additional trusted issuers. With any other SSO provider, only the trusted issuers appear.

Pick the tab for where your workloads get their tokens. You can use both: with Entra SSO, Azure workloads come through Azure workload identity federation and everything else through trusted issuers.

## Set up a token source (cont. 1)

> [tab] Trusted issuers
>
> A trusted issuer is a token issuer, other than your SSO provider's own sign-in, whose workload tokens Bifrost accepts. Trusted issuers work with every SSO provider, not only Entra. Bifrost trusts only the issuers you add, by exact URL: adding an AWS account trusts that account's tokens, never AWS as a whole.
>
> Under Additional trusted issuers, select Add issuer and fill in:
>
> | Field | What to enter |
> | - | - |
> | Name | A name unique among this provider's issuers, ignoring case, such as AWS prod. Mappings refer to the issuer by this name, and Token from lists it. |
> | Kind | AWS or Generic OIDC, as in the tabs below. |
> | Issuer URL | The issuer exactly as its tokens carry it in iss. It must be https (http only on localhost) with no user info, query or fragment. |
> | Audiences | What workloads request their tokens for, usually Bifrost's own URL. Separate several with commas. A token must carry one of them in aud. |
> | Workload ID claim | Generic OIDC only. The claim whose value you enter when mapping a workload. AWS always uses sub. |
>
> Select Test next to the issuer URL before you save. Bifrost fetches the issuer's discovery document and signing keys, and if that fails it says why, such as an HTTP error, a discovery document naming another issuer, or an address the gateway's outbound network policy blocks. To stop accepting an issuer's tokens without losing its mappings, turn off Trust this issuer, the switch on its row.
>
> > [tab] AWS
> >
> > With AWS IAM outbound identity federation, any workload that runs as an IAM role or user, such as a Lambda function, ECS task, EC2 instance or EKS pod, can ask AWS STS for a signed JWT addressed to Bifrost. The token's sub is the ARN of that role or user, and that ARN is what you map. Add one issuer per AWS account.
> >
> > 1. Turn on outbound identity federation
> >
