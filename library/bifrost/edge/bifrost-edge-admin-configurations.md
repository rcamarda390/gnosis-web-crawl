---
title: "Configurations"
category: edge
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/edge/admin-configurations.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Configurations."
relates_to:
---

# Configurations

> Source: https://docs.getbifrost.ai/edge/admin-configurations.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configurations.

> Set the fleet-wide options for Bifrost Edge: the organization certificate and how often agents check in.

The Configurations dashboard holds the fleet-wide settings for Edge. These are set once by an admin and apply to every machine.

Edge configuration dashboard with certificate authority and sync settings

## Organization certificate

Edge routes encrypted AI traffic through your Bifrost, which requires a trusted organization certificate on each machine. You can:

* Generate a new certificate, or
* Import an existing one.

The dashboard shows the active certificate's fingerprint and lets you copy or download it.

> [!NOTE]
>
> The private key is shown only when you generate or import a certificate. Store it safely, as it is not displayed again afterward.

## Sync interval

Agents check in with Bifrost on a set interval to pick up the latest policy and configuration. You can change how often this happens. A shorter interval means changes reach machines sooner. The interval has a minimum of a few seconds.

## Access

These settings are controlled by role-based access control. Only administrators with the right permission can view or change them.

## Next steps

* View the fleet in [Devices](by-subject/bifrost/edge/bifrost-edge-admin-devices.md).
* Approve or deny apps and MCP servers in [Approvals](by-subject/bifrost/edge/bifrost-edge-admin-approvals.md).
