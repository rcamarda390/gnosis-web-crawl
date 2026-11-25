---
title: "Corporate VPN, explained: Access Control Panel"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts/corporate-vpn.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Corporate VPN, explained: Access Control Panel."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-corporate-vpn.md
---

# Corporate VPN, explained

> Source: https://tailscale.com/docs/concepts/corporate-vpn.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Corporate VPN, explained: Access Control Panel.

## Access Control Panel

All VPNs need to be managed. Legacy hardware VPNs require devices to
be procured, tracked, deployed, and re-deployed as business needs
change by a corporate IT department.
Modern software VPNs need to be configured so only the resources an
employee should have access to are accessible to their computers.
If you build a business VPN from a toolbox-style solution, you have to
factor in a lot of IT time for future management.

Sophisticated modern business VPNs provide central inventory and access
control management.

The Tailscale admin console gives network administrators control over
the devices in the corporate network, the access each person has (and
thus, their devices), at both a high level where devices can be
categorized by tags and at a low-level where administrators can
restrict access to precise port numbers.
Access control is managed by using the Tailscale access control system:

```json
"grants": [
  // Engineering users, plus the president, can access port 22 (ssh)
  // and port 3389 (remote desktop protocol) on all servers, and all
  // ports on git-server or ci-server.
  {
    "src": ["group:engineering", "president@example.com"],
    "dst": ["*"],
    "ip": ["22", "3389"]
  },
  {
    "src": ["group:engineering", "president@example.com"],
    "dst": ["git-server", "ci-server"],
    "ip": ["*"]
  }
]
```

\[Missing snippet: visual\_policy\_editor.mdx]

Networks can be configured so employees can add their own
devices to the corporate network, or restricted so that IT must
authorize each piece of equipment beforehand.
By using an identity provider, authentication periods and MFA can be
required as a matter of corporate policy.

Sensible defaults mean that small businesses can also adopt Tailscale
without needing to configure any policies.
You can set up a simple modern corporate VPN in ten minutes,
download it today to give it a try.

[docs-access-control]: /docs/features/access-control

[xt-wireguard]: https://www.wireguard.com
