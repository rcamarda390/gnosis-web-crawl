---
title: "Supported SSO identity providers: What Tailscale accesses from identity providers"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/integrations/identity.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Supported SSO identity providers: What Tailscale accesses from identity providers."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-identity.md
---

# Supported SSO identity providers

> Source: https://tailscale.com/docs/integrations/identity.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Supported SSO identity providers: What Tailscale accesses from identity providers.

## What Tailscale accesses from identity providers

Tailscale uses OpenID Connect (OIDC) for authentication.

Tailscale requests the minimum access needed to function. When authenticating to Tailscale, you must share information about users' emails and their name. Some providers also share a user photo; in this case, Tailscale stores the photo URL but not the photo itself.

Tailscale only uses your organization's team membership to ensure users can join the tailnet for their organization. With the GitHub identity provider, Tailscale requests the minimum set of permissions needed to get team membership, which includes access to your repositories and project boards. Tailscale does not use any content in your repositories or project boards.

Tailscale requests the minimum number scopes required to operate, and the information on how we use your data can be found in our [privacy policy][co-privacy-policy].

[bl-passkeys]: /blog/passkeys

[bl-rotate-ssh-keys]: /blog/rotate-ssh-keys

[bl-sso-tax-cut]: /blog/sso-tax-cut

[co-privacy-policy]: /privacy-policy

[docs-acls]: /docs/features/access-control/acls

[docs-multifactor-auth]: /docs/multifactor-auth

[docs-passkeys]: /docs/integrations/identity/passkeys

[docs-sso-apple]: /docs/integrations/identity/apple-sso

[docs-sso-custom-oidc-additional-config]: /docs/integrations/identity/custom-oidc#additional-provider-configurations

[docs-sso-custom-oidc]: /docs/integrations/identity/custom-oidc

[docs-sso-github]: /docs/integrations/identity/github

[docs-sso-google]: /docs/integrations/identity/google-sso

[docs-sso-microsoft]: /docs/integrations/identity/entra

[docs-sso-okta]: /docs/integrations/identity/okta

[docs-sso-onelogin]: /docs/integrations/identity/onelogin

[docs-switch-idp]: /docs/integrations/identity/switch-identity-provider
