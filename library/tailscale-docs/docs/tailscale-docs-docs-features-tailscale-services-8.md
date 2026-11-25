---
title: "Tailscale Services: Service states"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-services.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale Services: Service states."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-services.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-services-7.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-services-9.md
---

# Tailscale Services

> Source: https://tailscale.com/docs/features/tailscale-services.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale Services: Service states.

## Service states

This section covers the states of Services in the admin console. In the Services page of the admin console, a Service can be in the following states:

* Pending approval: The Service has one or more hosts that have been advertised but are awaiting approval from an [Admin, Network admin, or Owner](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md).
* Needs configuration: The host has been defined but has an invalid or missing configuration.
* Connected: At least one host is actively advertising the Service.
* Offline: No hosts are currently advertising the Service.
* Pre-approved: A device has been automatically approved based on an auto-approval policy but is not yet advertising the Service.
* Draining: The host is in the process of draining, meaning it is no longer accepting new connections but is still handling existing ones.

## Limitations

Tailscale Services has the following limitations:

* TCP-only protocol support: Services currently only support TCP transport protocol, with UDP unavailable except through layer 3 endpoints on Linux that require additional operating system (OS) level configuration.
* No outgoing connections: Virtual IP addresses (TailVIPs) assigned to Services can only accept incoming connections, preventing any outgoing connections from being initiated.
* Linux-only layer 3 endpoints: Layer 3 endpoints that preserve packet boundaries only work on Linux and require additional tool configuration, such as iptables.
* Text and file endpoints: The Service configuration file method does not support text: or file: destinations. These are only available when using the tailscale serve CLI command.
* Limitations with multiple network interfaces: Service Hosts that have multiple network interfaces and define remote resource destinations might experience issues in specific circumstances. For example, a connection to a remote destination might fail if:
  * The Service Host (1) is a Linux device, (2) is running tailscaled without SO_MARK, (3) has multiple network interfaces, and (4) does not have the remote destination in its default route table. You can bypass this limitation by running tailscaled in [userspace-networking mode][docs-userspace-networking].
  * The Service Host (1) is a macOS device using the [Mac App Store or Standalone variant][docs-macos-variants], (2) has multiple network interfaces, and (3) does not have the remote endpoint in its default route table. In this case, you can bypass the issue by running the [open source macOS variant][docs-macos-variants-tailscaled] (which uses tailscaled in userspace-networking mode by default).
