---
title: "Group devices with tags: Apply a tag to a device (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tags.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Group devices with tags: Apply a tag to a device (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tags.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tags-5.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tags-7.md
---

# Group devices with tags

> Source: https://tailscale.com/docs/features/tags.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Group devices with tags: Apply a tag to a device (cont. 1).

## Apply a tag to a device (cont. 1)

To remove all tags from a device, use the --advertise-tags= flag without any values.

```shell
sudo tailscale login --advertise-tags=
```

> Note:
>
> You cannot remove tags using the --advertise-tags flag if the device uses an auth key. Instead, generate a new auth key with the new set of tags.

You might need to change the signed-in user on the device if it's already authenticated with another user. To re-authenticate with the current user, add the --force-reauth flag to the tailscale up command:

```shell
sudo tailscale up --advertise-tags=tag:server --force-reauth
```

#### Apply a tag to a device using the API

You can apply a tag to a device using the [Update device tags][co-api-update-tags] method from the [Tailscale API][docs-api].

To apply a tag this way, send a POST request for a device, with the body specifying the desired tags. For example:

```shell
curl https://api.tailscale.com/api/v2/device/11055/tags \
-u "tskey-<key>" \
-H "Content-Type: application/json" \
--data-binary '{"tags": ["tag:foo", "tag:bar"]}'
```

## Apply a tag from another tag

You can apply different tags from those in the [auth key][docs-auth-keys] when you authenticate, as long as each different tag is directly owned by an original tag applied to the auth key. Doing so replaces the device's existing tags.

To apply a different tag, the original tag must directly own the different tag. For example, if tag:a owns tag:b, you can apply tag:b to a device authenticated with an auth key that applied tag:a. However, if tag:a owns tag:b and tag:b owns tag:c, you cannot apply tag:c to a device authenticated with an auth key that applied tag:a, because tag:a does not directly own tag:c.

> Note:
>
> Important for OAuth authentication: When an OAuth client or auth key assigns tags to a device, the requested tags must either exactly match the full set of tags on the OAuth client or auth key, or each requested tag must be owned by one of the authenticating entity's tags as defined in the tagOwners section. The exact-match check does not consult tagOwners—it merely verifies the requested tags are identical to the authenticating tags. For any other combination, including applying a subset of tags, ownership must be explicitly configured in tagOwners.

Applying a tag from another tag is useful for larger infrastructure deployments, where you might need to tag many servers, typically using a deployment tool. For example, you could have your deployment system tagged with tag:deployment-1, which owns both tag:prod-2 and tag:test-2:

```json
  "TagOwners": {
    "tag:deployment-1": ["alice@tailscale.com"],
    "tag:prod-2": ["tag:deployment-1"],
    "tag:test-2": ["tag:deployment-1"],
  },
```

\[Missing snippet: visual\_policy\_editor.mdx]
