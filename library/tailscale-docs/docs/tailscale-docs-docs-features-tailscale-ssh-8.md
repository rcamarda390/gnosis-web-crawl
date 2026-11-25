---
title: "Tailscale SSH: Configure Tailscale SSH with check mode (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-ssh.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale SSH: Configure Tailscale SSH with check mode (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-ssh.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-ssh-7.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-ssh-9.md
---

# Tailscale SSH

> Source: https://tailscale.com/docs/features/tailscale-ssh.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale SSH: Configure Tailscale SSH with check mode (cont. 1).

## Configure Tailscale SSH with check mode (cont. 1)

> Note:
>
> Choosing to always require check mode may cause unexpected behavior with automation tools that open many SSH connections in a short time span, such as [Ansible][xt-ansible].

For example, to require check mode for Alice to SSH to devices tagged tag:prod as root and re-authenticate after 1h, but not require check mode for her to SSH to her own devices as non-root:

```json
{
  "grants": [
    {
      "src": ["*" ],
      "dst": ["*"],
      "ip": ["*"]
    }
  ],
  "ssh": [
    {
      "action": "accept",
      "dst": ["autogroup:self"],
      "src": ["alice@example.com"],
      "users": ["autogroup:nonroot"]
    },
    {
      "action": "check",
      "checkPeriod": "1h",
      "dst": ["tag:prod"],
      "src": ["alice@example.com"],
      "users": ["root"]
    }
  ]
}
```

\[Missing snippet: visual\_policy\_editor.mdx]

## Devices

* You can currently use Tailscale SSH to connect to only devices on your Tailscale network. Devices available behind subnet routers, but not running Tailscale, cannot use Tailscale SSH.
* You can currently use Tailscale SSH to connect to only Linux devices and macOS open source [tailscale + tailscaled CLI version devices][xt-gh-tailscale-tailscaled-macos]. You can connect from any device running Tailscale, regardless of platform.
* You cannot run Tailscale SSH on Synology or QNAP devices.
* Restarting the Tailscale daemon (tailscaled), for example, by performing an upgrade, will stop any existing Tailscale SSH session.

## Ports

Tailscale SSH assumes you use port 22 for SSH.

> Note:
>
> At this time, there is no way to configure Tailscale SSH to use a different port.

## SSH users

SSH access rules are evaluated based on their restrictiveness, so if both a check and an accept rule exist for a given connection, the check rule applies. This means that the user will be restricted by the SSH users in the check rule only, not also considering those allowed in the accept rule.

## SSH tests

You can write [SSH tests][docs-policy-syntax-sshtests] to assert that your SSH access rules are working as expected.

## Check mode

You can use check mode only on Tailscale SSH connections, not for plain SSH or other TCP connections running over Tailscale.

## OS user authentication on the client

Traditional SSH requires a local OS user on the client machine to be able to read their SSH key pair from files on disk. This effectively restricts which client-side OS users can SSH to remote machines.

Because Tailscale doesn't use a local SSH key pair for authentication, any OS user on the client machine can connect to SSH servers over Tailscale. The scope of this access is still restricted by [Tailscale access control policies][docs-access-control], which are enforced on the server side.

Tailscale SSH is an [improvement][ar-how-does-it-work] over traditional SSH for:

* servers and containers that use a single system user to run workloads
* single-user machines, like employees' laptops
* any machines that don't allow outbound SSH connections in Tailscale access control policies

Tailscale SSH may not be a good fit for:

* multi-user machines, where OS users on those machines have different SSH access permissions in Tailscale access control policies
* machines that have outbound Tailscale SSH access, where you do not trust the code running on those machines
* machines where you use authorized_keys to limit what commands remote users can run

You can mitigate this concern by using [check mode][ar-tailscale-ssh-check-mode-config] with checkPeriod set to always, which will prompt for SSO-based approval on every new connection.

If Tailscale SSH is not a good fit for your needs, you can still run traditional SSH servers and clients on top of Tailscale as the network layer. This provides you the standard SSH experience without exposing your servers to the internet.
