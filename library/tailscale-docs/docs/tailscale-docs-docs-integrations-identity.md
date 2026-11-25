---
title: "Supported SSO identity providers"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/integrations/identity.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Supported SSO identity providers."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-identity-2.md
---

# Supported SSO identity providers

> Source: https://tailscale.com/docs/integrations/identity.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Supported SSO identity providers.

Last validated Jan 5, 2026

Tailscale works on top of the identity provider (IdP) or single sign-on (SSO) provider that you already use.

## Set up an identity provider

When you activate your domain name with Tailscale for the first time, you must choose which identity provider you want to use.

You need to be an [Owner](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) of a tailnet to set up an identity provider.

## Supported native identity providers

Tailscale natively supports the following identity providers:

* [Apple][docs-sso-apple]
* [Google][docs-sso-google], including Gmail and Google Workspace (G Suite)
* [GitHub][docs-sso-github]
* [Microsoft][docs-sso-microsoft], including Microsoft Accounts, Office365, Active Directory, and Microsoft Entra ID
* [Okta][docs-sso-okta]
* [OneLogin][docs-sso-onelogin]

## Supported custom identity providers

In addition to the natively supported identity providers, Tailscale also lets you authenticate with [custom OpenID Connect (OIDC) providers][docs-sso-custom-oidc]. For the list of custom identity providers that Tailscale has successfully tested, refer to [Additional provider configurations][docs-sso-custom-oidc-additional-config].

## Support for passkeys

Tailscale supports the use of [passkey][docs-passkeys] authentication for any tailnet that you are authorized to join.

## Signing up with an email address

Tailscale does not support sign-up with email addresses. By design, Tailscale is not an identity provider—there are no Tailscale passwords.

Identity providers build robust infrastructure to handle identity and authentication, which are core and complex aspects of security. Tailscale delegates user authentication to identity providers because of their expertise, which lets Tailscale focus on areas like secure networking.

Using an identity provider is not only more secure than email and password, but it lets us automatically [rotate connection encryption keys][bl-rotate-ssh-keys], [follow security policies][docs-acls] set by your team such as multifactor authentication (MFA), and more.

For more information about why Tailscale is not an identity provider, refer to the [Tailscale doesn't want your password][bl-passkeys] and [SSO tax, cut][bl-sso-tax-cut] blog posts.

## Support for MFA

Tailscale supports two-factor and multifactor authentication.

Tailscale does not handle authentication itself. Instead, you can [enable MFA features][docs-multifactor-auth] in your single sign-on identity provider, and they will apply to all your apps, including Tailscale.

## Changing identity providers

For information about changing identity providers, refer to [Switch identity provider][docs-switch-idp].

> Note:
>
> Unfortunately, you cannot migrate your tailnet from/to GitHub or Apple as an identity provider.
