---
title: "Tailnet names and types: Display name"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts/tailnet-name.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailnet names and types: Display name."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailnet-name.md
---

# Tailnet names and types

> Source: https://tailscale.com/docs/concepts/tailnet-name.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailnet names and types: Display name.

## Display name

When you create a tailnet, it displays the private domain or public email address in the Tailscale authentication page, admin console page header, client UI, and the client CLI. For example, example.com, example@gmail.com, or user.github. Setting a custom display name gives your tailnet a recognizable name, making it easier for team members to identify which environment they are authenticating to, joining, or are currently using.

> Note:
>
> The display name can always be set and viewed in the admin console, and viewing it in the Tailscale client requires version 1.88 or later.

You must be an [Owner or Admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) to set or edit the tailnet display name.

1. Open the [General](https://console.tailscale.com/admin/settings/general) page of the admin console.
2. Enter the display name. Use letters, numbers, spaces, apostrophes, and hyphens.
3. Select Save.

The display name will appear anywhere your tailnet domain or email address typically displays. Display names can be up to 65 characters and can contain letters, numbers, spaces, apostrophes, and hyphens. You may not use periods or underscores.

## Legacy ID

> Note:
>
> In October 2025, this field was changed from Organization to Legacy ID and is only visible to existing tailnets prior to this field name change. Tailnets created after October 2025 will not display the Legacy ID field of the admin console.

> Note:
>
> If you previously used the Organization field for the [Tailscale API][docs-api], update your settings to use the Tailnet ID field instead.

The Legacy ID field is automatically assigned when creating a new tailnet and displays in the [General](https://console.tailscale.com/admin/settings/general) page of the admin console. If you used a custom domain, it displays as the domain name such as example.com. If it's an email using a public/shared domain, the email address displays such as user@gmail.com. This name displays in the admin console header, the tailnet login page, and in the Tailscale client and provides an indicator of the tailnet you are using. Once created, you cannot change this name.

[docs-api]: /docs/reference/tailscale-api

[docs-enabling-https]: /docs/how-to/set-up-https-certificates

[docs-machine-names]: /docs/concepts/machine-names

[docs-magicdns]: /docs/features/magicdns

[docs-sharing]: /docs/features/sharing

[docs-tailnet]: /docs/concepts/tailnet
