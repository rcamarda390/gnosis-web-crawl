---
title: "tsidp: Use tsidp to manage credentials"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tsidp.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use tsidp: Use tsidp to manage credentials."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tsidp.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tsidp-3.md
---

# tsidp

> Source: https://tailscale.com/docs/features/tsidp.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use tsidp: Use tsidp to manage credentials.

## Use tsidp to manage credentials

After you start your tsidp server, use the tsidp admin user interface to create, update, or delete an OIDC client.

### Create an OIDC client

1. Open the Tailscale OIDC Identity Provider URL that was provided by your tsidp application.
2. Select Create Client.
3. For Client Name, provide a name for the client.
4. For Redirect URIs, provide the one or more redirect URIs that users will be redirected to after authentication. Enter one redirect per line.
5. Select Create Client.
6. Copy both the Client ID and the Client Secret. The Client Secret will not be visible again, after you close the Add New OIDC Client page.
7. Use the Client ID and the Client Secret in your Hosted or SaaS applications as needed. Information on how to do so is application-specific, so it is not documented here.

### Update an OIDC client

1. Open the Tailscale OIDC Identity Provider URL that was provided by your tsidp application.
2. For the client that you want to update, select Edit.
3. Update the client name and redirect URIs as needed.
4. Select Update Client.

### Regenerate a client secret

1. Open the Tailscale OIDC Identity Provider URL that was provided by your tsidp application.
2. For the client whose secret you plan to update, select Edit.
3. Select Regenerate Secret.
4. Select OK to confirm you want to regenerate the secret.
5. Copy the new Client Secret. The Client Secret will not be visible again, after you close the Edit OIDC Client page.
6. Use the new Client Secret in your Hosted or SaaS applications as needed.

### Delete an OIDC client

1. Open the Tailscale OIDC Identity Provider URL that was provided by your tsidp application.
2. For the client that you want to delete, select Edit.
3. Select Delete Client.
4. Select OK to confirm you want to delete the client.

## Next steps

* To configure tsidp as an identity provider for [Proxmox][xt-proxmox], refer to the [tsidp Proxmox example][xt-github-tailscale-tsidp-proxmox].

* tsidp supports endpoints required and suggested by the [MCP Authorization specification][xt-mcp-authorization], including [Dynamic Client Registration][xt-rfc-7591]. For more information, refer to the following examples:

  * [MCP Client / Server][xt-github-tsidp-mcp-server]
  * [MCP Client / Gateway Server][xt-github-tsidp-mcp-gateway]

* As an alternative to using an auth key, you can use an OAuth client to pre-approve your tsidp instance. For more information, refer to [OAuth clients][docs-oauth-clients].

* For more information about tsidp configuration, refer to [tsidp configuration][docs-tsidp-configuration].

[docs-auth-keys]: /docs/features/access-control/auth-keys

[docs-edit-policies]: /docs/features/tailnet-policy-file/manage-tailnet-policies

[docs-enabling-https-configure]: /docs/how-to/set-up-https-certificates

[docs-grants-app-capabilities]: /docs/features/access-control/grants/grants-app-capabilities

[docs-magicdns-enable]: /docs/features/magicdns#enabling-magicdns

[docs-oauth-clients]: /docs/features/oauth-clients

[docs-tags-define-a-tag]: /docs/features/tags#define-a-tag

[docs-tags]: /docs/features/tags

[docs-tailnet-name-tailnet-dns-name]: /docs/concepts/tailnet-name#tailnet-dns-name

[docs-tailscale-identity]: /docs/concepts/tailscale-identity

[docs-tsidp-configuration]: /docs/reference/tsidp-configuration

[docs-tsnet]: /docs/features/tsnet

[xt-gh-tailscale-tailscale-ipn-localapi]: https://github.com/tailscale/tailscale/blob/main/ipn/localapi/localapi.go

[xt-github-tailscale-tsidp-proxmox]: https://github.com/tailscale/tsidp/blob/main/docs/proxmox/README.md

[xt-github-tailscale-tsidp]: https://github.com/tailscale/tsidp

[xt-github-tsidp-mcp-gateway]: https://github.com/tailscale/tsidp/blob/main/examples/mcp-gateway/README.md

## Next steps (cont. 1)

[xt-github-tsidp-mcp-server]: https://github.com/tailscale/tsidp/blob/main/examples/mcp-server/README.md

[xt-mcp-authorization]: https://modelcontextprotocol.io/specification/draft/basic/authorization

[xt-proxmox]: https://www.proxmox.com/

[xt-rfc-7591]: https://www.rfc-editor.org/rfc/rfc7591.html
