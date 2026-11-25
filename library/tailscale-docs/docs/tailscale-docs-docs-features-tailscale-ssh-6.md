---
title: "Tailscale SSH: Ensure Tailscale SSH is permitted in access control policies (cont. 4)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-ssh.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale SSH: Ensure Tailscale SSH is permitted in access control policies (cont. 4)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-ssh.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-ssh-5.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-ssh-7.md
---

# Tailscale SSH

> Source: https://tailscale.com/docs/features/tailscale-ssh.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale SSH: Ensure Tailscale SSH is permitted in access control policies (cont. 4).

## Ensure Tailscale SSH is permitted in access control policies (cont. 4)

```json
{
  "grants": [
    {
      "src": ["group:sre"],
      "dst": ["tag:prod"],
      "ip": ["*"]
    }
  ],
  "groups": {
    "group:sre": ["alice@example.com", "bob@example.com"]
  },
  "ssh": [
    {
      "action": "accept",
      "dst": ["tag:prod"],
      "src": ["group:sre"],
      "users": ["ubuntu", "root"]
    }
  ],
  "tagOwners": {
    "tag:prod": ["group:sre"]
  }
}
```

\[Missing snippet: visual\_policy\_editor.mdx]

It may be useful to match host users with login emails. For example, you can allow dave@example.com to authenticate as the host user dave. To allow any tailnet member in the login domain example.com to access devices in the production environment tagged tag:prod, as a user that matches their login email local-part:

```json
{
  "grants": [
    {
      "src": ["user:*@example.com"],
      "dst": ["tag:prod"],
      "ip": ["*"]
    }
  ],
  "ssh": [
    {
      "action": "accept",
      "dst": ["tag:prod"],
      "src": ["user:*@example.com"],
      "users": ["localpart:*@example.com"]
    }
  ]
}
```

\[Missing snippet: visual\_policy\_editor.mdx]

## Connect over SSH

Now that your access control policy permits SSH, and the destination host has Tailscale configured with SSH, you should be able to use Tailscale SSH.

To connect to a host named device in your tailnet:

```shell
ssh device
```

This example uses the [MagicDNS][docs-magicdns] hostname.

> Note:
>
> The MagicDNS hostname is automatically generated from the machine's name. You can [edit the machine name][docs-machine-names-renaming-a-machine] if you want to use a different name.

To use a user different from the local user, specify the user, for example, ubuntu:

```shell
ssh ubuntu@device
```

> Note:
>
> Some SSH clients may fail to connect to an SSH server using no authentication. In this case, you can simulate password authentication by adding +password to the username you are connecting to in the client:
>
> ```
> username: ubuntu+password
> password: [any]
> ```
>
> In this case you can enter any password, it does not need to match the user's actual password. Note that the string to add to the username is the literal string +password and not the user's password.

You can also connect over SSH to a node that is tagged and has been [shared][docs-sharing] with you, as long as the destination host has Tailscale configured with SSH and the destination's access control policy lets you connect over SSH.

In addition to hostnames, it is also possible to use [Tailscale IP addresses][docs-100-x-addresses] as SSH destinations. Tailscale IP addresses remain constant regardless of the device's physical location. Even if a device switches network connections, such as from Wi-Fi to a cellular network, its Tailscale IP address remains the same.

For example, connecting to a Tailscale IP address (like 100.64.0.1) would resemble:

```shell
ssh user@100.64.0.1
```

You cannot connect to a Tailscale SSH server using a non-Tailscale IP address.

## Transition from your existing SSH client to Tailscale SSH

When you enable Tailscale SSH, Tailscale claims port 22 for the Tailscale IP address (that is, only for traffic coming from your tailnet) on the devices for which you have enabled SSH, and routes SSH traffic for the device to an SSH server run by Tailscale, instead of your standard SSH server. Your SSH configuration (/etc/ssh/sshd_config) and keys (~/.ssh/authorized_keys) file will not be modified, which means that other SSH connections to the same host, not made over Tailscale, will still work.

## Rotate keys

Re-authenticating on the device will generate a new node key pair, store the private key locally, and share the public key with Tailscale for distribution.

To generate new node and SSH host keys:

```shell
tailscale up --ssh --force-reauth
```

## Disable Tailscale SSH from a device

Prior to disabling Tailscale SSH, ensure you have another way to SSH to the device, or else you may lose access to it.

Run tailscale set on the device with --ssh=false to disable Tailscale SSH:

```shell
tailscale set --ssh=false
```
