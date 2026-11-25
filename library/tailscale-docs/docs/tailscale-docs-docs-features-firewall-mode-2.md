---
title: "Firewall mode in tailscaled: How to verify it's working"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/firewall-mode.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Firewall mode in tailscaled: How to verify it's working."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-firewall-mode.md
---

# Firewall mode in tailscaled

> Source: https://tailscale.com/docs/features/firewall-mode.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Firewall mode in tailscaled: How to verify it's working.

## How to verify it's working

If you are running Tailscale outside of a container, you can verify the firewall mode by viewing the
tailscaled log output via journalctl:

```shell
journalctl -ru tailscaled
```

If you are running Tailscale inside a container, the way to view logs depends on the containerization
technology being used.

The log should have three lines that start with router:, with the first line showing the rule count.
The second line shows the reason a firewall mode was chosen, and the third line shows the firewall
mode currently in effect.

The log looks like the following when the TS_DEBUG_FIREWALL_MODE environment variable specifies
nftables:

```shell
router: router: nftables rule count: 0, iptables rule count: 0
router: router: envknob TS_DEBUG_FIREWALL_MODE=nftables set
router: router: using nftables
```

Similar output is shown when the TS_DEBUG_FIREWALL_MODE environment variable specifies iptables.

When the firewall mode selection heuristic is used, the output looks like:

```shell
router: router: nftables rule count: 0, iptables rule count: 0
router: router: nftables is available
router: router: using nftables
```

The possible reasons (shown in line 2 of the example output) are:

* iptables is available
* iptables is currently in use
* nftables is available
* nftables is currently in use

When neither iptables or nftables is supported, tailscaled silently chooses iptables, and
creates a runner that doesn't do anything. This is a scenario that usually only advanced users
experience, when they don't need Tailscale to configure the firewall rules and they prefer to do it
themselves.

[ar-heuristic]: #heuristic

[docs-netfilter-mode]: /docs/reference/netfilter-modes

[docs-tailscaled]: /docs/reference/tailscaled

[docs-userspace-networking]: /docs/concepts/userspace-networking
