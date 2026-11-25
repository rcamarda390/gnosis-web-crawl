---
title: "Group devices with tags: Apply a tag from another tag (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tags.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Group devices with tags: Apply a tag from another tag (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tags.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tags-6.md
---

# Group devices with tags

> Source: https://tailscale.com/docs/features/tags.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Group devices with tags: Apply a tag from another tag (cont. 1).

## Apply a tag from another tag (cont. 1)

In this configuration, an OAuth client with tag:deployment-1 can apply either tag:prod-2 or tag:test-2 to devices. An OAuth client whose only tag is tag:prod-2 can also apply tag:prod-2, since the tags are an exact match. However, if an OAuth client holds multiple tags and needs to apply only a subset of them, each requested tag must be owned by one of the authenticating tags. To support this, add the tag as its own owner:

```json
  "TagOwners": {
    "tag:deployment-1": ["alice@tailscale.com"],
    "tag:prod-2": ["tag:deployment-1", "tag:prod-2"],
    "tag:test-2": ["tag:deployment-1", "tag:test-2"],
  },
```

\[Missing snippet: visual\_policy\_editor.mdx]

You could generate an [auth key][docs-auth-keys] <key-1> with the tag tag:deployment-1, and make it available to the deployment tool. Then, depending on what workload you deploy, the system authenticates the device and applies the correct infrastructure tag, which enforces the correct [access controls][docs-access-control]. When spinning up a new production server, the deployment tool could tag the device as tag:prod-2:

```shell
sudo tailscale up --auth-key=<key-1> --advertise-tags=tag:prod-2
```

[ar-apply-a-tag-from-another-tag]: #apply-a-tag-from-another-tag

[ar-apply-a-tag-to-a-device]: #apply-a-tag-to-a-device

[ar-define-a-tag]: #define-a-tag

[ar-define-tag-owners]: #define-tag-owners

[ar-ownership-hierarchies]: #advanced-tag-hierarchies

[co-api-update-tags]: /api#tag/devices/POST/device/{deviceId}/tags

[co-contact-sales]: /contact/sales

[docs-100.x-addresses]: /docs/concepts/tailscale-ip-addresses

[docs-access-control]: /docs/features/access-control

[docs-acls]: /docs/features/access-control/acls

[docs-api]: /docs/reference/tailscale-api

[docs-app-connectors]: /docs/features/app-connectors

[docs-auth-keys]: /docs/features/access-control/auth-keys

[docs-cli]: /docs/reference/tailscale-cli

[docs-ephemeral-nodes]: /docs/features/ephemeral-nodes

[docs-exit-nodes]: /docs/features/exit-nodes

## Apply a tag from another tag (cont. 2)

[docs-ipsets]: /docs/features/tailnet-policy-file/ip-sets

[docs-node-keys]: /docs/concepts/node-keys

[docs-policy-syntax]: /docs/reference/syntax/policy-file

[docs-policy-syntax-tag-owners]: /docs/reference/syntax/policy-file#tag-owners

[docs-policy-syntax-tests]: /docs/reference/syntax/policy-file#tests

[docs-subnets]: /docs/features/subnet-routers

[docs-tailnet-policy-file]: /docs/reference/glossary#tailnet-policy-file

[docs-targets]: /docs/reference/targets-and-selectors
