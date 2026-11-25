---
title: "Configuring Linux DNS: systemd-resolved: Override DNS servers does not cover DHCP search domains (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/linux-dns.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Configuring Linux DNS: systemd-resolved: Override DNS servers does not cover DHCP search domains (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-linux-dns.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-linux-dns-3.md
---

# Configuring Linux DNS

> Source: https://tailscale.com/docs/reference/linux-dns.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuring Linux DNS: systemd-resolved: Override DNS servers does not cover DHCP search domains (cont. 1).

## systemd-resolved: Override DNS servers does not cover DHCP search domains (cont. 1)

On a host that uses netplan, add dhcp4-overrides under the interface in your netplan file in /etc/netplan/, then run sudo netplan apply. Add the same setting under dhcp6-overrides if the interface also uses DHCPv6.

```yaml
network:
  version: 2
  ethernets:
    enp1s0:
      dhcp4: true
      dhcp4-overrides:
        use-domains: false
```

On a host that uses NetworkManager, set ipv4.ignore-auto-dns on the connection, then reactivate the connection. Replace <connection-name> with the connection name from nmcli connection show. This setting also drops the DHCP nameservers from the connection. That is fine while the override is enabled, because the tailnet nameservers handle every query.

```shell
sudo nmcli connection modify "<connection-name>" ipv4.ignore-auto-dns yes
sudo nmcli connection up "<connection-name>"
```

To clear the domain once without changing any configuration file, run sudo resolvectl domain enp1s0 '' with the name of the DHCP interface. The DHCP client installs the domain again at the next lease renewal.

If you only need tailnet names to work, use the fully qualified MagicDNS name, such as myhost.tailnet-name.ts.net, instead of the bare name.

## DHCP dhclient overwriting /etc/resolv.conf

Without any DNS management system installed, DHCP clients like
dhclient and programs like tailscaled have no other options than
rewriting the /etc/resolv.conf file themselves, which results in
them sometimes fighting with each other. (For instance, a DHCP renewal
rewriting the resolv.conf resulting in loss of MagicDNS functionality.)

Possible workarounds are to use resolvconf or systemd-resolved.
[Issue 2334][xt-gh-tailscale-issue-2334] tracks making Tailscale react to other
programs updating resolv.conf so Tailscale can add itself back.

## DNS issues with Amazon Linux

On Amazon Linux, Tailscale's DNS can break due to an infinite forwarding loop. When Tailscale backs up and replaces /etc/resolv.conf with its own DNS server (100.100.100.100), systemd-resolved adds that address to the backup file. Later, when Tailscale re-reads the backup to find upstream DNS servers, it forwards queries to itself, creating a loop that breaks DNS resolution. This is especially known to occur on Amazon Linux 2023.

A workaround to this issue is to reconfigure systemd-resolved from Amazon's legacy mode to stub resolver mode by masking Amazon's custom configuration and pointing /etc/resolv.conf to the stub resolver.

```shell
mkdir -p /etc/systemd/resolved.conf.d
ln -sf /dev/null /etc/systemd/resolved.conf.d/resolved-disable-stub-listener.conf
ln -sf /run/systemd/resolve/stub-resolv.conf /etc/resolv.conf
```
