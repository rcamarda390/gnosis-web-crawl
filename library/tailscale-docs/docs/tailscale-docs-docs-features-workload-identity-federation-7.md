---
title: "Workload identity federation: Limitations"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/workload-identity-federation.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Workload identity federation: Limitations."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-workload-identity-federation.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-workload-identity-federation-6.md
---

# Workload identity federation

> Source: https://tailscale.com/docs/features/workload-identity-federation.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Workload identity federation: Limitations.

## Limitations

* The issuer that provides signed JSON Web Tokens (JWTs) to your workloads must be publicly accessible.

[ar-aws-issuer-url]: #get-your-aws-token-issuer-url

[ar-common-cloud-provider-token-formats]: #common-cloud-provider-token-formats

[ar-configure-admin-console]: #configure-federated-identities-in-the-admin-console

[ar-configure-api]: #configure-federated-identities-using-the-tailscale-api

[ar-configure-terraform-provider]: #configure-federated-identities-using-the-tailscale-terraform-provider

[ar-configure-tailscale-client-go-v2]: #configure-federated-identities-using-tailscale-client-go-v2

[ar-exchange-api]: #token-exchange-api

[ar-exchange-github-action]: #tailscale-github-action

[ar-exchange-tailscale-client-go-v2]: #tailscale-client-go-v2

[ar-exchange-terraform-provider]: #tailscale-terraform-provider

[ar-retrieve-the-client-id-in-the-admin-console]: #retrieve-the-client-id-in-the-admin-console

[ar-register-new-nodes-using-workload-identity]: #register-new-nodes-using-workload-identity

[ar-set-up]: #set-up-a-federated-identity

[co-api-post-keys]: /api#tag/keys/POST/tailnet/{tailnet}/keys

[docs-device-approval]: /docs/features/access-control/device-management/device-approval

[docs-ephemeral-nodes]: /docs/features/ephemeral-nodes

[docs-tags]: /docs/features/tags

[docs-tailscale-up]: /docs/reference/tailscale-cli/up

[docs-trust-credentials-scopes]: /docs/reference/trust-credentials#scopes

[xt-aws-outbound-getting-started]: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_outbound_getting_started.html

[xt-aws-token-claims]: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_outbound_token_claims.html

[xt-gh-subject-format]: https://docs.github.com/en/actions/reference/security/oidc#example-subject-claims

[xt-gh-token-claims]: https://docs.github.com/en/actions/reference/security/oidc#oidc-token-claims

## Limitations (cont. 1)

[xt-gcp-token-claims]: https://cloud.google.com/compute/docs/instances/verifying-instance-identity#token_format

[xt-azure-token-claims]: https://learn.microsoft.com/en-us/entra/identity-platform/id-token-claims-reference#payload-claims

[xt-terraform-tailscale]: https://registry.terraform.io/providers/tailscale/tailscale/latest

[xt-terraform-tailscale-federated-identity-resource]: https://registry.terraform.io/providers/tailscale/tailscale/latest/docs/resources/federated_identity

[xt-tailscale-client-go-v2]: https://github.com/tailscale/tailscale-client-go-v2

[xt-github-action]: https://github.com/tailscale/github-action

[xt-gh-permission-setting]: https://docs.github.com/en/actions/how-tos/secure-your-work/security-harden-deployments/oidc-in-cloud-providers#adding-permissions-settings
