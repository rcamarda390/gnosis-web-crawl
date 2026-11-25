---
title: "Enabling HTTPS: Check certificate status"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/how-to/set-up-https-certificates.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Enabling HTTPS: Check certificate status."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-how-to-set-up-https-certificates.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-how-to-set-up-https-certificates-2.md
---

# Enabling HTTPS

> Source: https://tailscale.com/docs/how-to/set-up-https-certificates.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Enabling HTTPS: Check certificate status.

## Check certificate status

Within the Tailscale admin console, you can check the TLS certificate status for any machine in your network, provided the machine is:

* online for your tailnet
* running Tailscale v1.56 or later

To check the certificate status:

1. Open the [Machines](https://console.tailscale.com/admin/machines) page of the admin console.
2. Find the machine whose certificate status you want to check. You can use the [search bar][docs-filter-devices-search-bar] or [filters][docs-filter-devices] to find a machine.
3. Select the machine.
4. Check the certificate status in the TLS certificate section of the machine page.

> Note:
>
> If a machine is offline, Tailscale will not be able to report its certificate status.

The following statuses can be reported for a machine's certificate:

* Valid
* Invalid
* Certificate expired
* No certificate found
* Upgrade client to check status

[docs-caddy-certificates]: /docs/integrations/web-servers/caddy/caddy-certificates

[docs-cli-cert]: /docs/reference/tailscale-cli#cert

[docs-encryption]: /docs/concepts/tailscale-encryption

[docs-filter-devices-search-bar]: /docs/features/access-control/device-management/how-to/filter#filter-with-the-search-bar

[docs-filter-devices]: /docs/features/access-control/device-management/how-to/filter

[docs-machine-names-renaming-a-machine]: /docs/concepts/machine-names#renaming-a-machine

[docs-magicdns-enabling-magicdns]: /docs/features/magicdns#enabling-magicdns

[docs-magicdns]: /docs/features/magicdns

[docs-tailnet-name-tailnet-dns-name]: /docs/concepts/tailnet-name#tailnet-dns-name

[docs-tailnet-name-generate-a-new-tailnet-dns-name]: /docs/concepts/tailnet-name#generate-a-new-tailnet-dns-name

[docs-tailnet-name]: /docs/concepts/tailnet-name

[docs-tailscaled]: /docs/reference/tailscaled

[xt-caddyserve]: https://caddyserver.com

[xt-gh-tailscale-caddy-tailscale]: https://github.com/tailscale/caddy-tailscale

## Check certificate status (cont. 1)

[xt-gh-tailscale-servetls]: https://github.com/tailscale/tailscale/blob/main/client/tailscale/example/servetls/servetls.go

[xt-go-tailscale-get-cert]: https://pkg.go.dev/tailscale.com/client/local#Client.GetCertificate

[xt-go-tls-cert]: https://pkg.go.dev/crypto/tls#Config.GetCertificate

[xt-letsencrypt-dns-challenge]: https://letsencrypt.org/docs/challenge-types/#dns-01-challenge

[xt-letsencrypt-rate-limits]: https://letsencrypt.org/docs/rate-limits/

[xt-letsencrypt]: https://letsencrypt.org

[xt-wikipedia-cert-transparency]: https://en.wikipedia.org/wiki/Certificate_Transparency
