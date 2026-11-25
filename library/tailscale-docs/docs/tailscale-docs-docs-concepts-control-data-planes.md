---
title: "Control and data planes"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts/control-data-planes.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Control and data planes."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-control-data-planes-2.md
---

# Control and data planes

> Source: https://tailscale.com/docs/concepts/control-data-planes.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Control and data planes.

Last validated Jan 5, 2026

Modern networks separate their operations into two distinct planes that work together: the [control plane][ar-control-plane] and the [data plane][ar-data-plane]. These planes maintain constant communication, and the separation helps organize network operations and makes networks more manageable, efficient, and reliable.

In a Tailscale network (known as a [tailnet][docs-tailnet]), the control plane operates through the Tailscale [coordination service][ar-coordination-server], while the data plane runs on each tailnet device.

## Control plane

The control plane is a vital part of a network that manages how data flows through the [data plane][ar-data-plane]. You can think of the control plane as an air traffic controller; it oversees the entire network and makes high-level decisions. It performs many tasks, including identity management, network configuration, connection coordination, and policy management.

* Authentication and identity functions of the control plane include validating device identities, maintaining [access control][docs-access-control] policies, tracking device registration and removal, and managing device authorization states.
* Network setup and maintenance functions of the control plane include distributing subnet routes, configuring DNS settings, managing [IP address assignments][docs-ip-and-dns-addresses], and updating network configurations.
* Connection coordination functions of the control plane include managing [NAT traversal][bl-how-nat-traversal-works], peer discovery, distributing device information, selecting optimal [DERP][docs-derp-servers] regions, and maintaining device state information.
* Policy management functions of the control plane include enforcing [access control][docs-access-control] policies, managing [subnet routing][docs-subnets] rules, implementing [exit node][docs-exit-nodes] configurations, and managing permissions.

## Coordination service

The Tailscale coordination service manages [control plane][ar-control-plane] operations and maintains a connection to all tailnet devices. It handles essential functions including device discovery, authentication, [key distribution][bl-tailscale-key-management], and policy enforcement. It also distributes routing configurations and access control policies to Tailscale clients on tailnet devices, which convert these high-level instructions into the lowest-level configuration the [data plane][ar-data-plane] can execute.

Additionally, the coordination service enables NAT traversal by managing endpoint information between devices and selecting optimal [DERP][docs-derp-servers] regions when [direct connections][docs-connection-types] aren't possible.

> Note:
>
> If the [coordination service becomes unavailable][docs-offline-coordination-server], tailnet devices can still communicate with pre-established connections and use cached network policies. However, they won't be able to establish new connections, alter their keys, or retrieve network policy updates until the coordination service comes back online. This is because Tailscale doesn't route any traffic through the coordination service, device keys are stored locally, and network policies are cached locally.

#### Device discovery and NAT traversal

One of the core functions of the coordination service is to maintain a registry of all devices in a tailnet. It also collects and manages device information, such as IP addresses, Tailscale client versions, public keys, location, and operating systems. The coordination service uses this information to populate device data on the Tailscale admin console, select [DERP servers][docs-derp-servers], apply [device posture][docs-device-posture] policies, and facilitate connections.

#### State, policies, and configurations

The Tailscale coordination service collects and distributes this device and network information across the tailnet. This information includes:
