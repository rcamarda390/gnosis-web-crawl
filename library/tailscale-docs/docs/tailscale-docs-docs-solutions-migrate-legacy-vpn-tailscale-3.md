---
title: "Migrate from a legacy VPN to Tailscale: Verify connectivity between the two devices"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/migrate-legacy-vpn-tailscale.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Migrate from a legacy VPN to Tailscale: Verify connectivity between the two devices."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-migrate-legacy-vpn-tailscale.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-migrate-legacy-vpn-tailscale-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-migrate-legacy-vpn-tailscale-4.md
---

# Migrate from a legacy VPN to Tailscale

> Source: https://tailscale.com/docs/solutions/migrate-legacy-vpn-tailscale.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migrate from a legacy VPN to Tailscale: Verify connectivity between the two devices.

## Verify connectivity between the two devices

Unlike many VPNs, which use a central gateway server between connections, Tailscale devices establish direct peer-to-peer connections.

1. To show that your two devices can communicate with each other, run a [Tailscale CLI][docs-cli] command. The Tailscale CLI runs on Linux, Windows, and macOS. (If you are running macOS, you need to [set up the Tailscale CLI][docs-cli-macos] on your device first.)

   At a command prompt on one of your tailnet's devices, ping the other device by running:

   ```shell
   tailscale ping <other-device-name-or-ip>
   ```

   You can determine the value to use for <other-device-name-or-ip> by going to the [Machines](https://console.tailscale.com/admin/machines) page and copying the name of the other device. Alternatively, you can copy the device IP address.

   The tailscale ping command typically responds with a pong message that indicates how long it took for your ping command to receive a response. This shows you that your devices are able to connect and communicate with each other.

2. For another command to get familiar with Tailscale, run:

   ```shell
   tailscale netcheck --verbose
   ```

   The tailscale netcheck command displays a report on your current physical network conditions. Included at the end of the report is the list of Designated Encrypted Relay for Packets (DERP) servers that Tailscale operates, and how long it takes your device to reach each server. DERP servers make the initial connection between devices to establish direct connections. In the case where direct connections are not possible, DERP servers handle [NAT traversal][bl-how-nat-traversal-works] for the devices.

   If you are running Android or iOS, you cannot run the Tailscale CLI. You can still ping other devices using the Tailscale client.

## Verify connectivity between the two devices (cont. 1)

   1. On Android, open the Tailscale app. The app shows the list of devices in your tailnet. Long press one of the other devices and then select the Count Down Timer icon. The app shows the result of ten pings from your device to the other device, unless the other device is not connected.
   2. On iOS, open the Tailscale app. The app shows the list of devices in your tailnet. Long press one of the other devices and then select Ping. The app shows the result of ten pings from your device to the other device, unless the other device is not connected.

With your tailnet in place, you can now move on to restricting access to a device.

## Configure access control to a device

Within your tailnet, you can restrict access based on users, groups, autogroups, tags, Tailscale IP addresses, and subnet ranges.

To read or update the access controls configured for your tailnet, open the [Access controls](https://console.tailscale.com/admin/acls) page of the admin console. This page shows the tailnet policy for the devices and users allowed to connect in your network. The policy stores as a [tailnet policy file][docs-tailnet-policy-file].

Tailscale initialized your tailnet policy file with a [default allow all access policy][docs-acl-samples-default-allow-all]. This lets you connect to and use Tailscale without restricting any traffic in your network and grants all devices in the tailnet access to all other devices in the tailnet.

To use a different policy that is less permissive than the default policy, edit your tailnet policy file. As an example, the following policy grants all users access to their own devices.

1. Open the [Access controls](https://console.tailscale.com/admin/acls) page of the admin console.

2. Within the View file tab, replace the contents with the following JSON:

   ```json
   {
     // All users can access their own devices.
     "grants": [
       {
         "src": ["autogroup:member"],
         "dst": ["autogroup:self"],
         "ip":  ["*"]
       }
     ]
   }
   ```

   \[Missing snippet: visual\_policy\_editor.mdx]

3. Select Save.

It is suitable for many use cases where you want to allow users to access their own devices, but not other devices in the tailnet.

The syntax for this policy contains the following:
