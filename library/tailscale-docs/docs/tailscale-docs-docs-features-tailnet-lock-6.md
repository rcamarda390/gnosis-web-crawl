---
title: "Tailnet Lock: Remove a signing node"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailnet-lock.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailnet Lock: Remove a signing node."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailnet-lock.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailnet-lock-5.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailnet-lock-7.md
---

# Tailnet Lock

> Source: https://tailscale.com/docs/features/tailnet-lock.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailnet Lock: Remove a signing node.

## Remove a signing node

You need to run this process from a node with a trusted Tailnet Lock key.

1. If you don't already have the Tailnet Lock public key for each node you want to remove as a signing node, [determine the Tailnet Lock public key][ar-determine-public-key].

2. On a node with a trusted Tailnet Lock key, run the [tailscale lock remove][docs-tailscale-lock-lock-remove] command, passing in the Tailnet Lock keys that you determined in the previous step.

   This example removes two signing nodes:

   ```shell
   tailscale lock remove tlpub:trusted-key7 tlpub:trusted-key8
   ```

   Replace these example values with your Tailnet Lock key or keys.

When you remove a signing node *Node-B* by running tailscale lock remove on node *Node-A*, by default all nodes previously signed by Node-B are re-signed with Node-A's key. You can disable this by passing in --re-sign=false to the tailscale lock remove command.

## Revoke a compromised signing node

If a signing node becomes compromised, revoke the compromised key by running the [tailscale lock revoke-keys][docs-tailscale-lock-revoke-keys] command. Once you revoke a key, you can no longer use it for Tailnet Lock. Any nodes that were previously signed by a revoked key lose their authorization and require a new signature.

> Note:
>
> If you want to remove a key that is not compromised, use the [tailscale lock remove][docs-tailscale-lock-lock-remove] command instead.

Revocation is a multi-step process that requires several signing nodes to co-sign the revocation. Each step uses the tailscale lock revoke-keys command.

1. Open a terminal on a signing node that does not have a compromised key.

2. Run the tailscale lock revoke-keys command.

   This example revokes two signing nodes - tlpub:compromised-key1 tlpub:compromised-key2 is a space-separated list of the keys to revoke:

   ```shell
   tailscale lock revoke-keys tlpub:compromised-key1 tlpub:compromised-key2
   ```

   Replace these example values with your Tailnet Lock key or keys.

   The output of this command contains a tailscale lock revoke-keys --cosign command, which you will use in the next step.

3. On another trusted signing node, run the tailscale lock revoke-keys --cosign command. The output of this command contains a new tailscale lock revoke-keys --cosign command. Repeat this process, always using the new output from each --cosign command, until the number of times you used --cosign exceeds the number of revoked keys. For example, if you revoked 3 keys, you need to run the tailscale lock revoke-keys --cosign command 4 times.

4. Finish the process by running the command that was output from the last use of --cosign except replace --cosign with --finish:

   ```shell
   tailscale lock revoke-keys --finish <hex-data>
   ```

   Replace this example value with your hex data.

## Revoke a compromised signing node (cont. 1)

By default, Tailscale will determine the appropriate point in the Tailnet Lock log to fork. If more signing nodes agree that a key should be revocable than not, then your tailnet uses the keys in the fork that Tailscale determined as still trustworthy, instead of the revoked keys.

If most of the signing nodes become compromised, you can disable and then re-enable Tailnet Lock itself.

## How Tailnet Lock works with other Tailscale features

Take the following into consideration for how Tailnet Lock works with other Tailscale features.

### Link-based node sharing

To use Tailnet Lock with [link-based node sharing][docs-sharing], a node shared into a tailnet with Tailnet Lock requires a signature before it is accessible.

To share nodes out of a tailnet with Tailnet Lock, the user who accepts the share invite needs to have their nodes signed in the locked tailnet before they can access the shared node.

### Tailscale SSH Console

You can use [Tailscale SSH Console][docs-tailscale-ssh-console] to establish an SSH session for a signed node in your tailnet, provided:

* your [tailnet policy file][docs-acls] permits network access.
* a [Tailscale SSH rule][docs-policy-syntax-ssh] permits SSH access.
