---
title: "Tailscale Peer Relays: Step 2: Create a peer relay policy"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/peer-relay.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale Peer Relays: Step 2: Create a peer relay policy."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-peer-relay.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-peer-relay-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-peer-relay-4.md
---

# Tailscale Peer Relays

> Source: https://tailscale.com/docs/features/peer-relay.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale Peer Relays: Step 2: Create a peer relay policy.

## Step 2: Create a peer relay policy

Before devices in the tailnet can use devices you designate as peer relays, you need to create a [grant][docs-grants] policy that lets them do so. The grant policy uses the tailscale.com/cap/relay [application capability][docs-grant-app-capabilities] to specify which devices can use the peer relay functionality. You can create the grant policy using the admin console's JSON editor, the [visual policy editor][docs-visual-editor], or the [Tailscale API][docs-tailscale-api].

To create a grant that enables peer relay capabilities using the JSON editor:

1. Open the [Access controls](https://console.tailscale.com/admin/acls/file) page of the admin console.
2. Select the JSON editor tab to update the tailnet policy file using JSON.
3. Locate the grants section of the policy file.
4. Add a policy to the grants section of the policy file that specifies the src (devices behind a restrictive NAT that need to be accessed through the peer relay), the dst (the peer relay device), and the peer-relay application capability. For example, the following example lets all devices with the tag tag:us-east-vpc use peer relays tagged with tag:us-east-relays.

```json
{
  "grants": [
    {
      "src": ["tag:us-east-vpc"], // Devices that can be accessed through the peer relay
      "dst": ["tag:us-east-relays"], // Devices functioning as peer relays for the src devices
      "app": {
        "tailscale.com/cap/relay": [] // The relay capability doesn't require any parameters
      }
    }
  ]
}
```

> Note:
>
> You can reference peer relay devices using [tags][docs-tags], hostname, [IP set][docs-ipsets], or Tailscale IP addresses in the dst field of the access rule. The app field must include the tailscale.com/cap/relay capability to enable peer relay functionality for the specified devices. It does not require any additional parameters.

## Step 2: Create a peer relay policy (cont. 1)

After you create the peer relay grant policy, devices in the tailnet can start using the peer relay for client-to-client connections when direct connections aren't possible. When a device can't connect directly to another device, it first checks for available peer relays in the tailnet. If no peer relays are available, the device falls back to using DERP servers.

> Warning:
>
> Avoid using overly permissive targets for the src field of the grant policy (such as *). For example, using * would make all devices in the tailnet attempt to use the peer relay devices in the dst, potentially leading to unintended traffic routing and high latency. Instead, specify precise device [tags][docs-tags], hostnames, or [IP sets][docs-ipsets] to limit which devices can use the peer relay.
>
> As a rule of thumb, the src devices in the grant policy should typically be devices in a stable physical location behind a strict NAT or firewall that prevents direct connections. This typically includes devices in corporate networks or cloud environments. It usually does not include mobile devices or laptops that frequently change locations and network conditions.

## Step 3: Observe peer relay traffic

Generate traffic to test the peer relay configuration. Then, use the tailscale status command to monitor the device's status and verify that it is functioning as a peer relay. When a tailnet device uses a peer relay, the connection type of that device changes to peer-relay.

Run the [tailscale status][docs-tailscale-cli-status] command and filter the output for peer-relay entries:

```shell
tailscale status | grep peer-relay
```

When a device is using a peer relay, it returns the device's connection type as peer-relay (instead of direct or relay). For example:

```shell
<tailscale-ip-address> <hostname> <user> <os> active; peer-relay <ip-address>:<udp-port>:vni:<vni-id>, tx <bytes-sent> rx <bytes-received>
```

> Tip:
>
> You can also use the [tailscale ping][docs-tailscale-cli-ping] command to test connectivity between devices and observe whether the connection uses a peer relay.
