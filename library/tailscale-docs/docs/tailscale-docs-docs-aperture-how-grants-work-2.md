---
title: "How Aperture grants work: Aperture grant fields (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/how-grants-work.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use How Aperture grants work: Aperture grant fields (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-how-grants-work.md
---

# How Aperture grants work

> Source: https://tailscale.com/docs/aperture/how-grants-work.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use How Aperture grants work: Aperture grant fields (cont. 1).

## Aperture grant fields (cont. 1)

The dst and ip fields are omitted because the destination is always the Aperture device. They apply only when you define the same grant in the tailnet policy file. For that comparison and the conversion steps, refer to [Aperture grants vs. tailnet policy file grants][docs-aperture-vs-tailnet-grants].

## How Aperture evaluates a request

Aperture resolves access at request time using the connecting user's Tailscale identity:

1. Identify the user. Aperture authenticates every connection through [Tailscale identity][docs-tailscale-identity], so there is no separate login step.
2. Collect matching grants. Aperture gathers every grant whose src matches the user's login, email, or group membership.
3. Merge capabilities. The capabilities from all matching grants combine into the user's effective access.
4. Check the requested action. Aperture matches models against the merged models patterns and MCP items against the mcp_* patterns. For a [model alias][docs-model-aliases], it matches the resolved destination, not the alias name. It then applies the precedence rules below.
5. Allow or deny. If a capability grants the requested access, the request proceeds. If nothing matches, Aperture denies the request, consistent with deny-by-default.

## Precedence and conflicts

Because grants are additive, multiple grants commonly apply to the same user. Two resolution rules determine the outcome when they overlap:

* Roles: the highest permission wins. If matching grants assign both admin and user roles, the user receives admin-level permissions.
* Model patterns: the most specific glob wins. When several models patterns match the destination model, Aperture uses the most specific one. For an alias, Aperture checks the resolved destination. For example, "anthropic/claude-opus-5-5" beats "anthropic/", which beats "". When two patterns are equally specific, the entry that appears earlier in the configuration wins.

These rules choose which matching entry takes effect within the combined access. They do not subtract access.

## Groups in grants

To use group: identifiers in a grant's src, the Aperture gateway needs group membership information. Tailscale does not send this information by default. Enable [visible groups][docs-visible-groups] by adding the tailscale.com/visible-groups node attribute to the Aperture device in your tailnet policy file. Aperture then checks group membership when a user makes a request.

## Next steps

* [Grant access to models][docs-grant-model-access]: Configure grants that control which models each user or group can use.
* [Grant access to MCP tools][docs-grant-mcp-tool-access]: Extend grants to MCP tools, resources, and templates.
* [Grant connector access by label][docs-grant-by-label]: Group connectors with labels and grant a whole group in one pattern.
* [Set up admin access][docs-set-up-admin-access]: Grant access to the admin dashboard and configuration.
* [How Aperture works][docs-how-aperture-works]: Understand how identity, routing, and telemetry fit together.

[ar-groups-in-grants]: #groups-in-grants

[ar-next-steps]: #next-steps

[docs-aperture-connectors-labels]: /docs/aperture/connectors/reference#connector-labels

[docs-aperture-grants]: /docs/aperture/configuration#grants

[docs-aperture-vs-tailnet-grants]: /docs/aperture/reference/aperture-vs-tailnet-grants

[docs-grant-by-label]: /docs/aperture/how-to/grant-connector-access-by-label

[docs-grant-mcp-tool-access]: /docs/aperture/how-to/grant-mcp-tool-access

[docs-grant-model-access]: /docs/aperture/how-to/grant-model-access

[docs-how-aperture-works]: /docs/aperture/how-aperture-works

[docs-manage-skills]: /docs/aperture/how-to/manage-skills

[docs-model-aliases]: /docs/aperture/model-aliases

[docs-set-up-admin-access]: /docs/aperture/how-to/set-up-admin-access

[docs-tailscale-grants]: /docs/features/access-control/grants/grants-app-capabilities

[docs-tailscale-identity]: /docs/concepts/tailscale-identity

[docs-visible-groups]: /docs/aperture/visible-groups
