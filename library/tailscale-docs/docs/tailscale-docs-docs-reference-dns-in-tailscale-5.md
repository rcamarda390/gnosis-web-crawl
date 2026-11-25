---
title: "DNS in Tailscale: The order of DNS resolvers (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/dns-in-tailscale.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use DNS in Tailscale: The order of DNS resolvers (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-dns-in-tailscale.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-dns-in-tailscale-4.md
---

# DNS in Tailscale

> Source: https://tailscale.com/docs/reference/dns-in-tailscale.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use DNS in Tailscale: The order of DNS resolvers (cont. 1).

## The order of DNS resolvers (cont. 1)

[ar-use-public-dns-records]: #public-dns-records

[docs-acls]: /docs/features/access-control/acls

[docs-cli-dns]: /docs/reference/tailscale-cli#dns

[docs-client-preferences-use-tailscale-dns-settings]: /docs/features/client/manage-preferences#use-tailscale-dns-settings

[docs-control-d]: /docs/integrations/control-d

[docs-grants]: /docs/features/access-control/grants

[docs-ip-and-dns-addresses]: /docs/concepts/ip-and-dns-addresses

[docs-linux-dns-resolved-override]: /docs/reference/linux-dns#systemd-resolved-override-dns-servers-does-not-cover-dhcp-search-domains

[docs-magicdns]: /docs/features/magicdns

[docs-nextdns]: /docs/integrations/nextdns

[docs-subnets]: /docs/features/subnet-routers

[docs-tailscale-ip-addresses]: /docs/concepts/tailscale-ip-addresses

[xt-cloudflare-what-is-1.1.1.1]: https://www.cloudflare.com/learning/dns/what-is-1.1.1.1

[xt-gh-tailscale-issue-1543]: https://github.com/tailscale/tailscale/issues/1543

[xt-google-public-dns]: https://developers.google.com/speed/public-dns/docs/using

[xt-quad9-access-using-ssh]: https://www.quad9.net/service/service-addresses-and-features

[xt-wikipedia-public-recursive-name-server]: https://en.wikipedia.org/wiki/Public_recursive_name_server
