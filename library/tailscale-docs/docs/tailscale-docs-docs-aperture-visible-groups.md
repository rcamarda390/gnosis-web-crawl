---
title: "Visible groups for Aperture"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/visible-groups.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Visible groups for Aperture."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-visible-groups-2.md
---

# Visible groups for Aperture

> Source: https://tailscale.com/docs/aperture/visible-groups.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Visible groups for Aperture.

Last validated Sep 28, 2026

Visible groups let Aperture resolve Tailscale group memberships so you can use group: identifiers in [grant src fields][docs-aperture-grants]. Without visible groups, Aperture can only match individual login names (alice@example.com) and tagged devices (tag:ci-runner). With visible groups enabled, you can grant model access or admin roles to entire teams.

Aperture supports two kinds of groups:

* Tailscale groups: defined in your [tailnet policy file][docs-tailnet-policy-file] (for example, group:engineering).
* SCIM groups: [synchronized from your identity provider][docs-user-group-provisioning] (for example, group:sales@example.com or matched by email like engineering@example.com).

## How it works

By default, the Tailscale control plane does not send group membership information to devices. To make groups available to Aperture, you add a tailscale.com/visible-groups [node attribute][docs-node-attributes] to your tailnet policy file targeting the Aperture device. After it's configured, the Aperture device receives group membership data for connecting users, and Aperture can evaluate group: entries in grant src fields.

For a detailed explanation of how visible groups work at the Tailscale platform level, refer to [group visibility on Tailscale clients][docs-group-visibility-clients].

## Prerequisites

Before you begin, make sure you have the following:

* An [Aperture gateway][docs-get-started] with at least one configured provider.
* Permission to edit your [tailnet policy file][docs-tailnet-policy-file]. You need to be an [Owner, Admin, or Network admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md).
* (Optional) [SCIM groups][docs-user-group-provisioning] configured if you want to match identity provider groups.

## Configure the node attribute

Add a tailscale.com/visible-groups [node attribute][docs-node-attributes] to your tailnet policy file. This tells the control plane which groups are visible to the Aperture device.

1. Go to the [Access controls](https://console.tailscale.com/admin/acls/file) page of the admin console.
2. Add a nodeAttrs entry that targets your Aperture device and specifies which groups to expose.

```json
"nodeAttrs": [
  {
    "target": ["tag:aperture"],
    "app": {
      "tailscale.com/visible-groups": [
        {
          "groups": ["*"]
        }
      ]
    }
  }
]
```

The "groups": ["*"] wildcard makes all groups visible to the Aperture device. To restrict visibility to specific groups, list them explicitly:

```json
"groups": [
  "group:engineering",
  "group:ai-users",
  "group:sales@example.com"
]
```

> Note:
>
> The tailnet policy file validation does not check whether the groups you list exist in your tailnet.

## Use groups in Aperture grants

After configuring the node attribute, you can use group: identifiers in grant src fields. Aperture evaluates group membership at request time using the identity of the connecting user.

\[Missing snippet: aperture\_grant\_dst\_note.mdx]

### Grant model access to a group

The following example grants members of group:ai-users access to all Anthropic models:

```json
{
  "grants": [
    {
      "src": ["group:ai-users"],
      "app": {
        "tailscale.com/cap/aperture": [
          { "role": "user" },
          { "models": "anthropic/**" }
        ]
      }
    }
  ]
}
```

### Grant admin access to a group

The following example grants admin access to members of group:aperture-admins and standard user access to members of group:ai-users:

```json
{
  "grants": [
    {
      "src": ["group:aperture-admins"],
      "app": {
        "tailscale.com/cap/aperture": [
          { "role": "admin" }
        ]
      }
    },
    {
      "src": ["group:ai-users"],
      "app": {
        "tailscale.com/cap/aperture": [
          { "role": "user" }
        ]
      }
    }
  ]
}
```

If a user matches both grants, the admin role takes precedence.

### Match SCIM groups

You can match SCIM groups using either the group: prefix or the group email directly:

* "group:sales@example.com": matches members of the SCIM group with that email.
* "sales@example.com": also matches SCIM group members by email.

Both formats work in grant src fields.
