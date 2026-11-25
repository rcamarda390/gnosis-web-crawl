---
title: "Tailscale SSH: Ensure Tailscale SSH is permitted in access control policies (cont. 2)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-ssh.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale SSH: Ensure Tailscale SSH is permitted in access control policies (cont. 2)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-ssh.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-ssh-4.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-ssh-6.md
---

# Tailscale SSH

> Source: https://tailscale.com/docs/features/tailscale-ssh.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale SSH: Ensure Tailscale SSH is permitted in access control policies (cont. 2).

## Ensure Tailscale SSH is permitted in access control policies (cont. 2)

##### acceptEnv examples

| acceptEnv | Permitted                         | Rejected                  |
| ----------- | --------------------------------- | ------------------------- |
| *         | FOO_A FOO_B FOO_OTHER BAZ |                           |
| FOO_*     | FOO_A FOO_B FOO_OTHER       | BAZ                     |
| FOO_?     | FOO_A FOO_B                   | FOO_OTHER BAZ         |
| FOO_A     | FOO_A                           | FOO_B FOO_OTHER BAZ |

#### Order of evaluation

SSH access rules are evaluated considering the most restrictive policies first:

* Check policies
* Accept policies

For example, if you have an access rule allowing the user alice@example.com to access a resource with an accept rule, and a rule allowing group:devops which alice@example.com belongs to, to access a resource with a check rule, then the check rule applies.

The only kinds of connections that are allowed are:

* From a user to their own devices, as any user including root.
* From a user to a tagged device, as any user including root.
* From a user to a [shared][docs-sharing] tagged device, as any user including root.
* From a tagged device to another tagged device, for any tags. An SSH access rule from a tagged device cannot be in [check mode][ar-tailscale-ssh-check-mode-config].

That is, the broadest policy allowed would be:

```json
{
  "grants": [
    {
      "src": ["*"],
      "dst": ["*"],
      "ip": ["*"]
    }
  ],
  "ssh": [
    {
      "action": "accept",
      "dst": ["autogroup:self"],
      "src": ["autogroup:member"],
      "users": ["root", "autogroup:nonroot"]
    },
    {
      "action": "accept",
      "dst": ["tag:prod"],
      "src": ["autogroup:member"],
      "users": ["root", "autogroup:nonroot"]
    },
    {
      "action": "accept",
      "dst": ["tag:prod"],
      "src": ["tag:logging"],
      "users": ["root", "autogroup:nonroot"]
    }
  ]
}
```

\[Missing snippet: visual\_policy\_editor.mdx]

## Ensure Tailscale SSH is permitted in access control policies (cont. 3)

#### SSH access rules in default access control policy

By default, new tailnets or existing tailnets that have not modified their access control policies have a usable but conservative Tailscale SSH access rule. To facilitate connectivity, Tailscale SSH is configured with a [default policy][docs-acl-samples-all-default] that lets the user access their own devices using check mode, as either root or non-root:

```json
"ssh": [
  {
    // any user can use Tailscale SSH to connect to their own devices
    // in check mode as a root or non-root user
    "action": "check",
    "src": ["autogroup:member"],
    "dst": ["autogroup:self"],
    "users": ["autogroup:nonroot", "root"]
  },
]
```

\[Missing snippet: visual\_policy\_editor.mdx]

You still need to opt in a destination device.

Modifying the access control policy for SSH overrides this default configuration, and removing it disables Tailscale SSH in your tailnet.

Important note about autogroup:nonroot

In the default ACL, the ssh rule uses autogroup:self for the dst field and autogroup:nonroot in the users field. If you change the dst field from autogroup:self to some other destination, such as an [ACL tag](by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tags.md), also consider replacing autogroup:nonroot in the users field. If you don't remove autogroup:nonroot from the users field, then anyone permitted by the src setting will be able to SSH in as any nonroot user on the dst device.

#### SSH access rule examples

To allow a user to only SSH to their own devices, as non-root:

```json
{
  "grants": [
    {
      "src": ["*"],
      "dst": ["*"],
      "ip": ["*"]
    }
  ],
  "ssh": [
    {
      "action": "accept",
      "dst": ["autogroup:self"],
      "src": ["autogroup:member"],
      "users": ["autogroup:nonroot"]
    }
  ]
}
```

\[Missing snippet: visual\_policy\_editor.mdx]

To allow group:sre to access devices in the production environment tagged tag:prod:
