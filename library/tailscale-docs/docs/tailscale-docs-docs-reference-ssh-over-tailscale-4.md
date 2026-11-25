---
title: "Protect your SSH servers using Tailscale: Tailscale SSH"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/ssh-over-tailscale.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Protect your SSH servers using Tailscale: Tailscale SSH."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-ssh-over-tailscale.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-ssh-over-tailscale-3.md
---

# Protect your SSH servers using Tailscale

> Source: https://tailscale.com/docs/reference/ssh-over-tailscale.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Protect your SSH servers using Tailscale: Tailscale SSH.

## Tailscale SSH

[Tailscale SSH][docs-tailscale-ssh] lets Tailscale manage the authentication and authorization of SSH connections in
your tailnet.

With Tailscale SSH, you can:

* SSH as normal, using Tailscale for authentication. With Tailscale SSH, Tailscale takes over port 22 for SSH connections incoming from the Tailscale network. Tailscale will authenticate and encrypt the connection over WireGuard, using Tailscale node keys. The SSH client and server will still create an encrypted SSH connection, but it will not be further authenticated.
* Verify high-risk connections with [check mode][docs-tailscale-ssh-check-mode]. Optionally require certain connections, or connections as certain users (for example, root), to re-authenticate before connecting. This lets the user access these high-risk applications for the next 12 hours or for a specified check period before re-authenticating again.

If you want to use Tailscale SSH for your SSH needs, follow the instructions at [Configure Tailscale SSH][docs-tailscale-ssh-configure-tailscale-ssh]. Otherwise, continue to the
next section.

## Getting started with SSH over Tailscale

These steps are an alternative to using [Tailscale SSH][docs-tailscale-ssh].

To get started:

### Step 1: Install and activate Tailscale on the SSH server

Tailscale is available for essentially any modern Linux distribution, though the installation instructions may vary slightly.

[Download Tailscale for Linux](https://tailscale.com/download/linux)

> Note:
>
> For more sophisticated [access controls][docs-access-control], consider using [ACLs][docs-acls] or [grants][docs-grants]. If desired,
> configure the SSH server with a [tag][docs-tags].

### Step 2: Install and activate Tailscale on the client machine

[Download Tailscale](https://tailscale.com/download)

### Step 3: Connect to the SSH server using Tailscale

On the SSH server, look up its Tailscale IP using tailscale ip. Assuming that your account name is username and the
IP address is 100.100.123.123:

```shell
ssh username@100.100.123.123
```

> Note:
>
> If [MagicDNS][docs-magicdns] is enabled on your Tailscale network, simply connect to the SSH
> server's hostname. For example, for a server named myserver: ssh username@myserver

[bl-rotate-ssh-keys]: /blog/rotate-ssh-keys

[bl-tailscale-key-management]: /blog/tailscale-key-management

[docs-access-control]: /docs/features/access-control

[docs-acls]: /docs/features/access-control/acls

[docs-grants]: /docs/features/access-control/grants

[docs-magicdns]: /docs/features/magicdns

[docs-secure-server-ubuntu]: /docs/how-to/secure-ubuntu-server-with-ufw

[docs-tags]: /docs/features/tags

[docs-tailscale-ssh-check-mode]: /docs/features/tailscale-ssh#configure-tailscale-ssh-with-check-mode

[docs-tailscale-ssh-configure-tailscale-ssh]: /docs/features/tailscale-ssh#configure-tailscale-ssh

[docs-tailscale-ssh]: /docs/features/tailscale-ssh
