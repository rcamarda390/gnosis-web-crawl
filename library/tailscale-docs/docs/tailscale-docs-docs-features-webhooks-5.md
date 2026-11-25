---
title: "Webhooks: Events payload (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/webhooks.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Webhooks: Events payload (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-webhooks.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-webhooks-4.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-webhooks-6.md
---

# Webhooks

> Source: https://tailscale.com/docs/features/webhooks.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Webhooks: Events payload (cont. 1).

## Events payload (cont. 1)

```json
[
  {
    "timestamp": "2022-09-21T13:37:51.658918-04:00",
    "version": 1,
    "type": "test",
    "tailnet": "example.com",
    "message": "This is a test event",
    "data": null
  },
  {
    "timestamp": "2022-09-21T13:59:02.949217-04:00",
    "version": 1,
    "type": "nodeCreated",
    "tailnet": "example.com",
    "message": "Node alice-workstation1.yak-bebop.ts.net created",
    "data": {
      "nodeID": "nFJw3SRKTM59",
      "deviceName": "alice-workstation1.yak-bebop.ts.net",
      "managedBy": "alice@example.com",
      "actor": "alice@example.com",
      "url": "https://console.tailscale.com/admin/machines/100.12.345.67"
    }
  },
  {
    "timestamp": "2022-09-21T13:59:02.949278-04:00",
    "version": 1,
    "type": "nodeNeedsApproval",
    "tailnet": "example.com",
    "message": "Node alice-workstation1.yak-bebop.ts.net needs approval",
    "data": {
      "nodeID": "nFJw3SRKTM59",
      "deviceName": "alice-workstation1.yak-bebop.ts.net",
      "managedBy": "alice@example.com",
      "actor": "alice@example.com",
      "url": "https://console.tailscale.com/admin/machines/100.12.345.67"
    }
  },
  {
    "timestamp": "2022-09-21T13:59:15.966728-04:00",
    "version": 1,
    "type": "nodeApproved",
    "tailnet": "example.com",
    "message": "Node alice-workstation1.yak-bebop.ts.net approved",
    "data": {
      "nodeID": "nFJw3SRKTM59",
      "deviceName": "alice-workstation1.yak-bebop.ts.net",
      "managedBy": "alice@example.com",
      "actor": "admin@example.com",
      "url": "https://console.tailscale.com/admin/machines/100.12.345.67"
    }
  },
  {
    "timestamp": "2023-04-21T13:59:15.966728-04:00",
    "version": 1,
    "type": "nodeDeleted",
    "tailnet": "example.com",
    "message": "Node alice-workstation1.yak-bebop.ts.net deleted",
    "data": {
      "nodeID": "nFJw3SRKTM59",
      "deviceName": "alice-workstation1.yak-bebop.ts.net",
      "managedBy": "alice@example.com",
      "actor": "admin@example.com",
      "url": "https://console.tailscale.com/admin/machines/100.12.345.67"
    }
  },
  {
    "timestamp": "2022-09-27T09:51:46.512946-07:00",
    "version": 1,
    "type": "policyUpdate",
    "tailnet": "example.com",
    "message": "Tailnet policy file updated",
    "data": {
      "newPolicy": "{\n\t\"acls\": [\n\t\t{\"action\": \"accept\", \"src\": [\"autogroup:member\"], \"dst\": [\"*:*\"]},\n\t],\n}",
      "oldPolicy": "{\n\t\"acls\": [\n\t\t{\"action\": \"accept\", \"src\": [\"*\"], \"dst\": [\"*:*\"]},\n\t],\n}",
      "url": "https://console.tailscale.com/admin/acls",
      "actor": "admin@example.com"
    }
  },
  {
    "timestamp": "2022-11-08T10:26:08.775392-08:00",
    "version": 1,
    "type": "nodeKeyExpiringInOneDay",
    "tailnet": "example.com",
    "message": "Node alice-workstation1.yak-bebop.ts.net key expiring in less than one day",
    "data": {
      "nodeID": "nFJw3SRKTM59",
      "url": "https://console.tailscale.com/admin/machines/100.12.345.67",
      "deviceName": "alice-workstation1.yak-bebop.ts.net",
      "managedBy": "alice@example.com",
      "actor": "expiring-node-key-marker",
      "expiration": "2022-11-08T18:44:46.979292Z"
    }
  },
  {
    "timestamp": "2022-11-08T10:45:08.775392-08:00",
    "version": 1,
    "type": "nodeKeyExpired",
    "tailnet": "example.com",
    "message": "Node alice-workstation1.yak-bebop.ts.net key recently expired",
    "data": {
      "nodeID": "nFJw3SRKTM59",
      "url": "https://console.tailscale.com/admin/machines/100.12.345.67",
      "deviceName": "alice-workstation1.yak-bebop.ts.net",
      "managedBy": "alice@example.com",
      "actor": "expiring-node-key-marker",
      "expiration": "2022-11-08T18:44:46.979292Z"
    }
  },
  {
    "timestamp": "2023-02-27T11:49:25.208092-08:00",
    "version": 1,
    "type": "userRoleUpdated",
    "tailnet": "example.com",
    "message": "User alice@example.com role changed",
    "data": {
      "user": "alice@example.com",
      "url": "https://console.tailscale.com/admin/users?q=alice%40example.com",
      "actor": "admin@example.com",
      "oldRoles": ["Member"],
      "newRoles": ["Member", "IT admin"]
    }
  }
]
```
