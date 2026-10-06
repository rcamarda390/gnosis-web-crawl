---
title: "Devices"
category: edge
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/edge/admin-devices.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Devices."
relates_to: []
---

# Devices

> Source: https://docs.getbifrost.ai/edge/admin-devices.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Devices.

> View the machines running Bifrost Edge, who they belong to, and the AI apps and MCP servers installed on each.

The Devices dashboard lists every machine running the Edge agent. Each agent reports in on a regular cycle, so the list reflects the current state of the fleet.

<Frame>
  <img src="https://mintcdn.com/bifrost/60LFLR_6YbjQbw-C/media/edge/edge-devices-view.png?fit=max&auto=format&n=60LFLR_6YbjQbw-C&q=85&s=a1b30819ece77e422aaca7554b7eb8a5" alt="Bifrost Edge devices dashboard listing machines across the fleet" width="3758" height="2640" data-path="media/edge/edge-devices-view.png" />
</Frame>

## Fleet summary

The top of the dashboard shows totals for the fleet: number of devices, a breakdown by operating system, and counts of AI apps and MCP servers by status (approved, pending, denied).

## Per-device information

The list shows the following for each device, and you can open a device for its full detail:

| Field | Description |
| - | - |
| Hostname | The machine's name. |
| Owner | The user signed in on the device (name and email). |
| Platform | Operating system, version, and architecture. |
| Agent version | The version of Edge running on the machine. |
| AI apps | Number of AI apps installed, with versions on hover. |
| MCP servers | Number of MCP servers configured on the device. |
| First seen | When the device first enrolled. |
| Last active | The most recent check-in. |

<Frame>
  <img src="https://mintcdn.com/bifrost/60LFLR_6YbjQbw-C/media/edge/edge-devices-details-view.png?fit=max&auto=format&n=60LFLR_6YbjQbw-C&q=85&s=9229fdcca7e03b0ae2afd2b539b4f9b1" alt="Device detail panel showing installed apps, MCP servers, and owner" width="3754" height="2622" data-path="media/edge/edge-devices-details-view.png" />
</Frame>

## Filters

You can narrow the list by:

* Hostname or owner
* Platform (macOS, Windows, Linux)
* A specific installed AI app or MCP server
* Approval status (pending, approved, or denied)

## Device detail

Opening a device shows its installed AI apps and versions, its configured MCP servers and the tools each exposes, and the owner. From here you can also approve or deny apps and MCP servers, or remove the device.

***

## Next steps

* Approve or deny apps and MCP servers in [Approvals](/edge/admin-approvals).
* Set fleet-wide options in [Configurations](/edge/admin-configurations).

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
