---
title: "Tailnet policy file: Sections (cont. 3)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailnet-policy-file.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailnet policy file: Sections (cont. 3)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailnet-policy-file.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailnet-policy-file-2.md
---

# Tailnet policy file

> Source: https://tailscale.com/docs/features/tailnet-policy-file.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailnet policy file: Sections (cont. 3).

## Sections (cont. 3)

| Section               | What it's for                                                                                     | Resources                                                             |
| --------------------- | ------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------- |
| derpMap             | Customize the DERP servers that a tailnet uses.                                                   | [Syntax reference →][docs-network-policy-options-derpmap]             |
| disableIPv4         | Disable using IPv4 in a tailnet.                                                                  | [Syntax reference →][docs-network-policy-options-disableipv4]         |
| OneCGNATRoute       | Modify the routes the Tailscale clients generate.                                                 | [Syntax reference →][docs-network-policy-options-onecgnatroute]       |
| randomizeClientPort | Control whether devices prefer a random port number or the default 41641 for WireGuard traffic. | [Syntax reference →][docs-network-policy-options-randomizeclientport] |

[ar-sections]: #sections

[docs-acl-tests-syntax]: /docs/reference/syntax/policy-file#tests

[docs-acls-syntax]: /docs/reference/syntax/policy-file#acls

[docs-acls]: /docs/features/access-control/acls

[docs-app-connectors]: /docs/features/app-connectors

[docs-autoapprovers-syntax]: /docs/reference/syntax/policy-file#auto-approvers

[docs-derp-servers]: /docs/reference/derp-servers

[docs-device-posture]: /docs/features/device-posture

[docs-exit-nodes]: /docs/features/exit-nodes

[docs-gitops]: /docs/gitops

[docs-grants-syntax]: /docs/reference/syntax/policy-file#grants

[docs-grants]: /docs/features/access-control/grants

[docs-groups-syntax]: /docs/reference/syntax/policy-file#groups

[docs-hosts-syntax]: /docs/reference/syntax/policy-file#hosts

## Sections (cont. 4)

[docs-ipsets-syntax]: /docs/reference/syntax/policy-file#ip-sets

[docs-ipsets]: /docs/features/tailnet-policy-file/ip-sets

[docs-network-policy-options-derpmap]: /docs/reference/syntax/policy-file#derpmap

[docs-network-policy-options-disableipv4]: /docs/reference/syntax/policy-file#disableipv4

[docs-network-policy-options-onecgnatroute]: /docs/reference/syntax/policy-file#onecgnatroute

[docs-network-policy-options-randomizeclientport]: /docs/reference/syntax/policy-file#randomizeclientport

[docs-network-policy-options]: /docs/reference/syntax/policy-file#network-policy-options

[docs-nodeattr-syntax]: /docs/reference/syntax/policy-file#node-attributes

[docs-osi-l3]: /docs/concepts/tailscale-osi#network-layer

[docs-osi-l7]: /docs/concepts/tailscale-osi#application-layer

[docs-postures-syntax]: /docs/reference/syntax/policy-file#postures

[docs-ssh-syntax]: /docs/reference/syntax/policy-file#ssh

[docs-ssh-tests-syntax]: /docs/reference/syntax/policy-file#ssh-tests

[docs-subnets]: /docs/features/subnet-routers

[docs-tag-owners-syntax]: /docs/reference/syntax/policy-file#tag-owners

[docs-tags]: /docs/features/tags

[docs-tailscale-ssh]: /docs/features/tailscale-ssh

[docs-targets-groups]: /docs/reference/targets-and-selectors#groups

[xt-hujson]: https://github.com/tailscale/hujson
