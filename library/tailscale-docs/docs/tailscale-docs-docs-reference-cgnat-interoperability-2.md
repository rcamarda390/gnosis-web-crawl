---
title: "CGNAT interoperability: Limitations"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/cgnat-interoperability.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use CGNAT interoperability: Limitations."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-cgnat-interoperability.md
---

# CGNAT interoperability

> Source: https://tailscale.com/docs/reference/cgnat-interoperability.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CGNAT interoperability: Limitations.

## Limitations

* Linux only by design. Other platforms do not implement a CGNAT drop rule.
* No partial range control.
* Does not address [via][docs-access-controls-via] route restrictions for CGNAT rules.

### Interaction with nodivert

Before disable-linux-cgnat-drop-rule being available, [--netfilter-mode=nodivert][docs-netfilter-modes-nodivert] was a recommended solution for letting devices to continue using Tailscale and reach internal CGNAT-addressed services simultaneously.

If both disable-linux-cgnat-drop-rule and nodivert are configured, nodivert takes precedence. You are expected to manage firewall behavior manually in this mode.

[docs-access-controls-via]: /docs/features/access-control/grants/grants-via

[docs-ip-addresses]: /docs/concepts/tailscale-ip-addresses

[docs-netfilter-modes-nodivert]: /docs/reference/netfilter-modes#nodivert

[docs-policy-file-attr]: /docs/reference/syntax/policy-file#attr

[docs-tailnet-policy-file]: /docs/features/tailnet-policy-file

[ln-least-privilege]: /learn/principle-of-least-privilege
