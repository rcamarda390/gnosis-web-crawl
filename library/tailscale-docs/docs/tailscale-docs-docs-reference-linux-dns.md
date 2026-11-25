---
title: "Configuring Linux DNS"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/linux-dns.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Configuring Linux DNS."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-linux-dns-2.md
---

# Configuring Linux DNS

> Source: https://tailscale.com/docs/reference/linux-dns.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuring Linux DNS.

Last validated Nov 9, 2026

There are [an incredible number of ways][bl-sisyphean-dns-client-linux] to configure DNS on Linux.

Tailscale attempts to interoperate with any Linux DNS configuration it
finds already present. Unfortunately, some are not entirely amenable
to cooperatively managing the host's DNS configuration.

## NetworkManager + systemd-resolved

If you're using both NetworkManager and systemd-resolved (as in
common in many distros), you'll want to make sure that
/etc/resolv.conf is a symlink to
/run/systemd/resolve/stub-resolv.conf. That should be the
default. If not,

```shell
sudo ln -sf /run/systemd/resolve/stub-resolv.conf /etc/resolv.conf
```

When NetworkManager sees that symlink is present, its default behavior
is to use systemd-resolved and not take over the resolv.conf file.

After fixing, restart everything:

```shell
sudo systemctl restart systemd-resolved
sudo systemctl restart NetworkManager
sudo systemctl restart tailscaled
```

## systemd-resolved: Override DNS servers does not cover DHCP search domains

On a host that uses systemd-resolved, enabling [Override DNS servers][docs-dns-override] in the admin console does not redirect every query to the tailnet nameservers. Two kinds of names still go to the DNS server that another interface received from DHCP:

* Names under a search domain that the other interface received from DHCP. Examples are printer.attlocal.net on a home network and ip-10-0-0-5.us-west-2.compute.internal on an EC2 instance.
* Bare single-label names, such as myhost in ssh myhost. systemd-resolved never sends a single-label name upstream as is. It expands the name with the search domains of every interface first, in an order Tailscale does not control, and the DHCP domain often sorts ahead of the tailnet's .ts.net domain. Home gateways commonly answer myhost.attlocal.net with the LAN address of that host, so the MagicDNS name is never tried.

The cause is how systemd-resolved routes queries. With the override enabled, tailscaled gives the tailscale0 link the nameserver [100.100.100.100][docs-quad100], the tailnet search domain, the catch-all routing domain ~., and the default route. That is the strongest configuration systemd-resolved offers for one link. systemd-resolved still sends each query to the link whose domain matches the most labels of the name. The catch-all domain ~. matches zero labels, so a DHCP domain such as attlocal.net wins for every name under it. Every other name routes through tailscale0 as expected.

To confirm this is the problem, compare the links:

```shell
resolvectl status
```

With the override enabled, the tailscale0 link lists 100.100.100.100 under DNS Servers and lists your tailnet domain and ~. under DNS Domain. If another link lists a domain under DNS Domain, names under that domain go to that link's DNS server.

To fix this, stop the DHCP client from installing the search domain on the other interface.
