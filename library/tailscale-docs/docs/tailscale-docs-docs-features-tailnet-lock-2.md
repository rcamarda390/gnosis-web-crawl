---
title: "Tailnet Lock: How it works (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailnet-lock.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailnet Lock: How it works (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailnet-lock.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailnet-lock-3.md
---

# Tailnet Lock

> Source: https://tailscale.com/docs/features/tailnet-lock.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailnet Lock: How it works (cont. 1).

## How it works (cont. 1)

  The TKA storage mechanism is a cryptographic chain. The TKA can grow unbounded as customers change the tailnet's configuration.

For more information about the architecture of Tailnet Lock, refer to [Tailnet Lock white paper][docs-tailnet-lock-whitepaper].

## Disablement secrets

Disablement secrets are long passwords generated during the process of enabling Tailnet Lock. Because disabling Tailnet Lock is a security-relevant operation, you must have a disablement secret if you want to disable Tailnet Lock. If the disablement procedure lacked authorization checks, a compromised coordination server could trivially disable Tailnet Lock (and all its protections) to attack a tailnet as if Tailnet Lock wasn't running.

You get your disablement secrets only when you initialize Tailnet Lock. Make sure that you securely store them. Some options include using your organization's secure storage like a password manager, or printing them and storing them in a secure safe. During Tailnet Lock initialization, you can optionally generate a disablement secret for Tailscale support. This way, Tailscale support could disable Tailnet Lock in case of an issue with how we've implemented Tailnet Lock, or if you have lost your disablement secret.

## Tailnet key authority

To determine which Tailnet Lock keys to trust, nodes implement a new subsystem, called the tailnet key authority (TKA). The TKA tracks and updates the set of Tailnet Lock keys available to sign node keys. You specify the initial set of trusted lock keys when you enable Tailnet Lock. You can [add][ar-add-a-signing-node] or [remove][ar-remove-a-signing-node] keys to change the set of trusted Tailnet Lock keys. The coordination server publishes the set of trusted Tailnet Lock keys across your tailnet.

## Enable Tailnet Lock

You need to be an [Owner, Admin, or IT admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) of a tailnet to enable Tailnet Lock.

Tailnet Lock is not enabled by default. With Tailnet Lock enabled, all existing nodes in the tailnet have signatures provided by a trusted node in your tailnet.

> Note:
>
> Ensure the nodes that you want to lock with Tailnet Lock are running Tailscale v1.46.1 or later.

Enabling Tailnet Lock requires using the [tailscale lock init][docs-tailscale-lock-lock-init] command. Use the Tailscale admin console to make it easier to create the tailscale lock init command values.

Enable Tailnet Lock UI

1. Open the [Device management](https://console.tailscale.com/admin/settings/device-management) page of the admin console. Ensure that you log into the same tailnet for both the admin console and the Tailscale clients running on the signing nodes.
2. Select Enable Tailnet Lock.
3. In the Add signing nodes section, select Add signing node.
4. Select the nodes whose Tailnet Lock keys you want to trust. You must select at least two signing nodes.
5. (Optional): In the Configure disablement options section, specify whether to send a [disablement secret][ar-disablement-secrets] to Tailscale support. When Send disablement secret to Tailscale support is enabled, this option will create an extra disablement secret that is automatically transmitted to Tailscale support. This way, Tailscale support could disable Tailnet Lock in case of an issue with how we've implemented Tailnet Lock, or if you have lost your disablement secret.
6. In the Run command from signing node section, copy the tailscale lock init command.
7. Open a terminal window on one of the signing nodes you selected.
8. Paste in the tailscale lock init command that you copied from the admin console and press ENTER.
