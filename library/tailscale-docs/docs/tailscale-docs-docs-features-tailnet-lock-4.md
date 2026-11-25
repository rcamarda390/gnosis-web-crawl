---
title: "Tailnet Lock: Add a node to a locked tailnet"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailnet-lock.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailnet Lock: Add a node to a locked tailnet."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailnet-lock.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailnet-lock-3.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailnet-lock-5.md
---

# Tailnet Lock

> Source: https://tailscale.com/docs/features/tailnet-lock.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailnet Lock: Add a node to a locked tailnet.

## Add a node to a locked tailnet

If you have already enabled Tailnet Lock and want to add an additional node, you need to sign the new node's [node key][bl-tailscale-key-management-node-keys].

You have two options to add a node:

* Use a Tailscale client app signing link. This is possible only for macOS, Windows, and iOS. *We are working on Android.*
* Use the [tailscale lock sign][docs-tailscale-lock-lock-sign] command, which is part of the [Tailscale CLI][docs-cli]. This is possible only for Linux, macOS, and Windows.

Both options require access to the Tailscale admin console, because retrieving information for the node key to add is possible only through the [Machines](https://console.tailscale.com/admin/machines) page of the admin console.

## Use a client app to add a node

1. Open the [Machines](https://console.tailscale.com/admin/machines) page of the admin console. Ensure that you log into the same tailnet for both the admin console and the Tailscale clients running on the signing nodes.
2. Select the node that needs a signature. Look for the Locked out badge in the machines list, or use the  [property:locked-out](https://console.tailscale.com/admin/machines?q=property%3Alocked-out) filter to find all devices that are locked out.
3. Select Sign machine.
4. In the Sign machine dialog, you have 3 tabs to choose from, to add the node.
   * In the Desktop tab, if you are on a macOS or Windows device that is a signing node, select Sign this node. Otherwise, select Copy signing URL, send the URL to a signing node, and open the URL on the signing node. Either process opens the Tailscale client and lets you add the node.

   * In the Mobile tab, if you are on an iOS device that is a signing node, scan the QR code to open the Tailscale client, then add the node. Alternatively, select Copy signing URL, send the URL to a signing node, and open the URL on the signing node. Either process opens the Tailscale client and lets you add the node.

     > Note:
     >
     > Using a QR code to add a node is currently supported only on iOS devices.

   * In the CLI tab, select the Copy icon to copy the [tailscale lock sign][docs-tailscale-lock-lock-sign] command. Run the command on a signing node to add the node.

## Use the CLI to add a node

Use the [tailscale lock sign][docs-tailscale-lock-lock-sign] command to add a node.

This example adds a node:

```shell
tailscale lock sign nodekey:1abddef1 tlpub:abcdef12
```

* nodekey:1abddef1 is the node key for the node you want to add to your tailnet.
* tlpub:abcdef12 is an optional Tailnet Lock key for a trusted signing node, to use for key rotation.

Replace these example values with your actual node key and optional Tailnet Lock key.

You can determine the tailscale lock sign command either using the admin console or using the [Tailscale CLI][docs-cli].

To determine the tailscale lock sign command using the admin console:

1. Open the [Machines](https://console.tailscale.com/admin/machines) page of the admin console. Ensure that you log into the same tailnet for both the admin console and the Tailscale clients running on the signing nodes.
2. Select the node that needs to be signed. Look for the Locked out badge in the machines list, or use the [property:locked-out](https://console.tailscale.com/admin/machines?q=property%3Alocked-out) filter to find all devices that are locked out.
3. Select Sign node.
4. Select CLI.
5. Copy the tailscale lock sign command needed to sign the node.
6. Run the command on a signing node to add the node.

Alternatively, to determine the tailscale lock sign command using the Tailscale CLI:

1. On the node that you want to add to your tailnet, run:

   ```shell
   tailscale lock status
   ```

2. In the output of tailscale lock status, copy the tailscale lock sign command needed to sign the node.

3. Then, on a node with a trusted Tailnet Lock key, run the command you copied in the previous step:

   ```shell
   tailscale lock sign nodekey:<your-node-key> tlpub:<your-tailnet-lock-key>
   ```

   Replace these example values with your actual node key and optional Tailnet Lock key.
