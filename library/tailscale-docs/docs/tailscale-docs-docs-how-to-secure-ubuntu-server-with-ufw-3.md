---
title: "Use ufw to lock down an Ubuntu server: (Optional) enable multifactor authentication (MFA) for all SSH connections"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/how-to/secure-ubuntu-server-with-ufw.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Use ufw to lock down an Ubuntu server: (Optional) enable multifactor authentication (MFA) for all SSH connections."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-how-to-secure-ubuntu-server-with-ufw.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-how-to-secure-ubuntu-server-with-ufw-2.md
---

# Use ufw to lock down an Ubuntu server

> Source: https://tailscale.com/docs/how-to/secure-ubuntu-server-with-ufw.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use ufw to lock down an Ubuntu server: (Optional) enable multifactor authentication (MFA) for all SSH connections.

## (Optional) enable multifactor authentication (MFA) for all SSH connections

Now that your server can only be accessed by using Tailscale, you can enforce login
rules in using your Tailscale network's [identity provider][docs-sso-providers],
knowing they will apply to all your SSH connections too.

For example, you may want to configure your identity provider to [require multifactor authentication (MFA)][docs-multifactor-auth] for every sign-in.

> Note:
>
> Thanks to */u/mgozmovies* whose experimentation and
> [write-up on /r/Tailscale][xt-reddit-restrict-ssh]
> inspired this topic.

[co-download-linux]: /download/linux

[docs-install]: /docs/how-to/quickstart

[docs-ip-and-dns-addresses]: /docs/concepts/ip-and-dns-addresses

[docs-key-expiry]: /docs/features/access-control/key-expiry

[docs-multifactor-auth]: /docs/multifactor-auth

[docs-sso-providers]: /docs/integrations/identity

[xt-digital-ocean-console]: https://www.digitalocean.com/docs/droplets/resources/console

[xt-digital-ocean-linux-distros]: https://www.digitalocean.com/products/linux-distribution/ubuntu

[xt-reddit-restrict-ssh]: https://old.reddit.com/r/Tailscale/comments/hwnc0l/restricting_ssh_access_to_tailscale_interface_on

[xt-ubuntu-docs-ufw]: https://help.ubuntu.com/community/UFW
