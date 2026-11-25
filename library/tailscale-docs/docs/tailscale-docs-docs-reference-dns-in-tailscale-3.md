---
title: "DNS in Tailscale: Public DNS records"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/dns-in-tailscale.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use DNS in Tailscale: Public DNS records."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-dns-in-tailscale.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-dns-in-tailscale-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-dns-in-tailscale-4.md
---

# DNS in Tailscale

> Source: https://tailscale.com/docs/reference/dns-in-tailscale.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use DNS in Tailscale: Public DNS records.

## Public DNS records

If you prefer not to manage DNS settings through the admin console, you can instead publish records on your public-facing DNS server if you have one. The DNS names can be looked up (converted to a private IP address) by anyone on the internet, but because [Tailscale IP addresses][docs-tailscale-ip-addresses] are only accessible to users of your network, this is relatively harmless.

Almost every organization already has a public DNS server for routing email and publishing a website, so this is easier than setting up an internal private DNS server.

Tailscale does not offer a DNS server, so you need to use one you run yourself or one offered by your cloud, domain host, or DNS provider.

> Note:
>
> Public DNS names might take a while to propagate after you add them.

## Test DNS configurations

Traditionally, network admins use tools like nslookup to review DNS responses for various domains. However, on some platforms, nslookup doesn't use DNS information provided by the operating system, and returns incorrect results. You'll likely notice this issue when using split DNS or MagicDNS, which rely on advanced DNS features.

To test DNS settings on different platforms, Tailscale recommends the following approaches:

#### macOS

Use the native dscacheutil command:

```shell
dscacheutil -q host -a name <domain-or-magic-dns-hostname>
```

For example, searching for the IP address for a MagicDNS hostname:

```shell
dscacheutil -q host -a name my-server
```

This command will return information similar to the following:

```shell
name: my-server.example.ts.net
ip_address: 100.15.193.72
```

#### Windows

Use the Windows PowerShell Resolve-DnsName command:

```powershell
Resolve-DnsName -Name <domain-or-magic-dns-hostname>
```

> Warning:
>
> On Windows, avoid using nslookup for testing split DNS or MagicDNS. The nslookup command queries a single DNS server directly and doesn't honor Name Resolution Policy Table (NRPT) rules or other DNS policies that Tailscale uses for split DNS. This can cause nslookup to show incorrect results even when your actual applications (browsers, curl, ping) resolve DNS correctly.
>
> The Resolve-DnsName PowerShell cmdlet properly honors NRPT rules and provides accurate results for split DNS testing.

For example, searching for a MagicDNS hostname returns:

```powershell
PS C:\> Resolve-DnsName -Name my-server

Name                       Type   TTL   Section   IPAddress
----                       ----   ---   -------   ---------
my-server.example.ts.net   AAAA   600   Answer    fd7a:115c:a1e0:ab12:4843:cd96:6251:c348
my-server.example.ts.net   A      600   Answer    100.15.193.72
```

#### Linux

## Test DNS configurations (cont. 1)

Linux implements its DNS support using a DNS server listening on 127.0.0.x, so nslookup returns correct results in spite of its naive approach. Use nslookup to debug DNS responses on Linux.
