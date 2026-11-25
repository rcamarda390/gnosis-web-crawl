---
title: "Use Control D: Priority for tagged devices"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/integrations/control-d.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Use Control D: Priority for tagged devices."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-control-d.md
---

# Use Control D

> Source: https://tailscale.com/docs/integrations/control-d.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use Control D: Priority for tagged devices.

## Priority for tagged devices

Since nodeAttrs are additive and can apply to multiple devices, you can use priority values to control which Control D profile takes precedence. For example, a single tailnet node might match multiple profiles. One targeting tag:server, and another targeting both tag:server and tag:secure-server.

If the tag:server profile includes a Control D override, but you want a more specific override for tag:secure-server, you can assign a higher priority to that profile. To do this, add a priority suffix ?priority=1 and ?priority=2 (and so on) to the attr entries. The higher the priority number, the higher the priority.

For example, in these attr entries:

```json
{
  "nodeAttrs": [
    {
      "target": ["tag:server"],
      "attr": [
        "controld:<resolver-uid-1>?priority=1",
      ],
    },
    {
      "target": ["tag:secure-server"],
      "attr": [
        "controld:<resolver-uid-2>?priority=2",
      ],
    },
  ],
}
```

\[Missing snippet: visual\_policy\_editor.mdx]

In the above example, devices with only tag:server match the lower priority <resolver-uid-1> profile. Devices with both tag:server and tag:secure-server match both profiles, but Tailscale prioritizes <resolver-uid-2> because of the higher priority.

Tailscale strips the priority suffix before sending the data to Control D.

[docs-dns]: /docs/reference/dns-in-tailscale

[docs-dns-global-nameservers]: /docs/reference/dns-in-tailscale#global-nameservers

[docs-dns-restricted-nameservers]: /docs/reference/dns-in-tailscale#restricted-nameservers

[docs-tailnet-policy-file]: /docs/features/tailnet-policy-file

[xt-control-d]: https://controld.com/

[xt-control-d-endpoint]: https://docs.controld.com/docs/devices

[xt-control-d-resolver-id]: https://docs.controld.com/docs/devices#setting-up

[xt-wiki-dns-over-https]: https://en.wikipedia.org/wiki/DNS_over_HTTPS

[co-contact-sales]: /contact/sales
