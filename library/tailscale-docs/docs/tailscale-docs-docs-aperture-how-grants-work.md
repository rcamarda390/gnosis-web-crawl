---
title: "How Aperture grants work"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/how-grants-work.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use How Aperture grants work."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-how-grants-work-2.md
---

# How Aperture grants work

> Source: https://tailscale.com/docs/aperture/how-grants-work.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use How Aperture grants work.

Last validated Sep 29, 2026

Aperture uses *grants* to control access to models and MCP capabilities. For setup instructions, refer to [Next steps][ar-next-steps].

## The grants model

Aperture grants build on the [Tailscale grants framework][docs-tailscale-grants] and share two properties:

* Deny-by-default. Network access to the Aperture gateway does not grant access to models or MCP capabilities. Users need a matching grant for each capability.
* Additive and allow-only. Each grant only *adds* access. There is no deny rule. A user's effective access combines the access from every grant whose src matches their identity. To remove access, narrow or remove the grants that provide it. You cannot subtract access with another rule.

If you are coming from the tailnet policy file, this is the key difference: there is no deny in grants. You express policy entirely through what you allow.

## Anatomy of a grant

A grant pairs a set of identities with a set of capabilities:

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

* src lists who the grant applies to. Entries can be individual users ("alice@example.com"), SCIM groups by email, Tailscale groups ("group:ai-users"), or tags ("tag:ci"). Use a tag to grant access to non-user devices, such as a CI runner or service, that connect to Aperture. Matching a group: entry requires [visible groups][ar-groups-in-grants].
* app["tailscale.com/cap/aperture"] is an array of capability objects describing what the matched identities can do. Common capabilities include role for the user's permission level, models for glob patterns over provider/model names, and the MCP fields mcp_tools, mcp_resources, and mcp_templates. Operational fields such as custom headers, quotas, hooks, and CORS settings also belong here.

For the complete list of capability fields and their syntax, refer to the [grants configuration reference][docs-aperture-grants].

## Aperture grant fields

An Aperture configuration grant uses two fields:

* src works the same as in a network grant. It accepts users, SCIM groups, Tailscale groups, and tags. Matching is exact, so globs such as tag:prod-* do not match.
* app["tailscale.com/cap/aperture"] holds a fixed set of Aperture-defined fields, not free-form application capabilities. The resource fields models, connectors, and the mcp_* fields take glob patterns over slash-separated names. In these patterns, * matches one segment and ** matches zero or more. role takes the exact string "user" or "admin". This field controls access, so most of an Aperture grant lives here.

The connectors field also accepts label:<name>, which matches every connector carrying that [label][docs-aperture-connectors-labels]. Like tag: and group: in src, label matching is exact and does not expand wildcards.

The skills field controls which skills library sources users can discover. Its patterns match <source-id>/<skill-name>, and it also accepts label:<label> for every source with that label. Like the other resource fields, skills only adds visibility. The enable_skill_authoring field controls whether users can create and import personal skills. It's on by default, and an explicit true in any matching grant overrides false. Refer to [Manage skills][docs-manage-skills].

A matching label grants access to the whole connector. Because grants are additive, a label pattern widens access and never restricts it. A sensitivity label such as restricted therefore records intent but does not restrict access. Refer to [Grant connector access by label][docs-grant-by-label].

New Aperture gateways rely on this form. The shipped configuration grants all users access to all models and grants label:system for the built-in aperture system connector. Aperture denies requests that do not match these or other grants. Narrow or remove the shipped grants to restrict access.
