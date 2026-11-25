---
title: "Workload Identity: Set up a token source (cont. 4)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/workload-identity/overview.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Workload Identity: Set up a token source (cont. 4)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-workload-identity-overview.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-workload-identity-overview-3.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-workload-identity-overview-5.md
---

# Workload Identity

> Source: https://docs.getbifrost.ai/enterprise/workload-identity/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Workload Identity: Set up a token source (cont. 4).

## Set up a token source (cont. 4)

> > Generic OIDC trusted issuer with a successful test, audience https://bifrost.example.com and workload ID claim sub
> >
> > A Generic OIDC issuer after a successful test, naming workloads by their sub claim.
> >
> > Bifrost takes a token from a generic issuer only when its workload ID is mapped to a service account. Every other token, including your people's when the same provider runs your SSO, goes to the normal sign-in path untouched, so a generic issuer usually needs no rule.
> >
> > The exception is your SSO app's own client ID. People's tokens carry it too, so mapping it would let anyone who signs in run as that service account. To map it, turn on Tell people's tokens apart with a rule and set a rule that only workload tokens pass, such as the client ID claim equals the token's sub:
> >
> > Generic OIDC issuer with workload ID claim cid, the Tell people's tokens apart with a rule switch on, and the rule cid equals the token's sub
> >
> > A rule that accepts only tokens where cid equals the token's sub, which holds for client-credentials tokens but not for a person's.
> >
> > Without the rule, Bifrost refuses that mapping, and refuses a provider save that removes the rule while such a mapping exists. A mapping that loses its rule another way, such as through config.json, shows Needs a people rule and takes no tokens until the rule is back.
> >
> > 3. Map the workload to a service account
> >
> > Add a workload identity with the issuer and, as Workload identifier, the value of the workload ID claim in the workload's token.
> >
> > Add workload identity form with Token from set to a Generic OIDC issuer, a workload identifier and a name
> >
> > Mapping a workload by the value of its token's workload ID claim.
> >
> > 4. Call Bifrost
> >
> > The workload gets a token from its issuer and sends it as the bearer token:
> >
> > ```bash theme={null}
> > # TOKEN is a token from the trusted issuer, addressed to Bifrost.

## Set up a token source (cont. 5)

> > curl https://bifrost.example.com/v1/chat/completions \
> >   -H "Authorization: Bearer $TOKEN" \
> >   -H "Content-Type: application/json" \
> >   -d '{"model": "openai/gpt-4o-mini", "messages": [{"role": "user", "content": "Hello"}]}'
> > ```
>
> How mappings follow an issuer. Mappings refer to an issuer by its name, and each records the issuer's kind, URL and workload ID claim from when it was made, so a mapping never silently moves to a different issuer:
>
> * While any workload is mapped on an issuer, Bifrost refuses a provider save that changes its kind, issuer URL or workload ID claim. Disconnect those mappings first, or add the new issuer under another name.
> * Renaming or removing an issuer is allowed. Its mappings take no tokens, and show the issuer as turned off or removed, until an issuer with that name is back.
> * If an issuer changes anyway, for example in config.json, its mappings show that the issuer changed and take no tokens until you map the workloads again.
>
> Trusted issuers are saved with the provider, so they are replaced if you switch to another identity provider. They can also be set in config.json or Helm; see Declarative configuration.
