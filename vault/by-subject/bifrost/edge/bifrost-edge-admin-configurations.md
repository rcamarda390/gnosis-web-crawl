---
title: "Configurations"
category: edge
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/edge/admin-configurations.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Configurations."
relates_to: []
---

# Configurations

> Source: https://docs.getbifrost.ai/edge/admin-configurations.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Configurations.

> Set the fleet-wide options for Bifrost Edge: the organization certificate and how often agents check in.

The Configurations dashboard holds the fleet-wide settings for Edge. These are set once by an admin and apply to every machine.

<Frame>
  <img src="https://mintcdn.com/bifrost/60LFLR_6YbjQbw-C/media/edge/edge-settings.png?fit=max&auto=format&n=60LFLR_6YbjQbw-C&q=85&s=bc2519637e18b28efa7a267f79f5f57f" alt="Edge configuration dashboard with certificate authority and sync settings" width="3322" height="2612" data-path="media/edge/edge-settings.png" />
</Frame>

## Organization certificate

Edge routes encrypted AI traffic through your Bifrost, which requires a trusted organization certificate on each machine. You can:

* Generate a new certificate, or
* Import an existing one.

The dashboard shows the active certificate's fingerprint and lets you copy or download it.

<Note>
  The private key is shown only when you generate or import a certificate. Store it safely, as it is not displayed again afterward.
</Note>

## Sync interval

Agents check in with Bifrost on a set interval to pick up the latest policy and configuration. You can change how often this happens. A shorter interval means changes reach machines sooner. The interval has a minimum of a few seconds.

## Access

These settings are controlled by role-based access control. Only administrators with the right permission can view or change them.

***

## Next steps

* View the fleet in [Devices](/edge/admin-devices).
* Approve or deny apps and MCP servers in [Approvals](/edge/admin-approvals).

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
