---
title: "Aperture configuration reference: grants (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: grants (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-8.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-10.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: grants (cont. 1).

## grants (cont. 1)

* "*": Matches everyone.
* "alice@example.com": Matches a specific Tailscale login name.
* "group:engineering": Matches members of a Tailscale group or SCIM group. Requires [visible groups][docs-aperture-visible-groups] enabled for the Aperture gateway.
* "engineering@example.com": Matches members of a SCIM group (by email). Requires [visible groups][docs-aperture-visible-groups] enabled for the Aperture gateway.
* "tag:ci-runner": Matches a tagged device.

#### Model access

Each models field accepts one glob pattern string in provider/model format. To grant access to several specific models, use a separate capability entry for each. Do not use an array in a models field.

For [model aliases][docs-aperture-model-aliases], Aperture matches models against the destination, not the alias name. The following examples show model access patterns:

| Pattern              | Matches                                                      |
| :------------------- | :----------------------------------------------------------- |
| ""               | All models from all providers                                |
| "anthropic/"     | All Anthropic models                                         |
| "openai/gpt-5.5"   | Exactly openai/gpt-5.5                                     |
| "*/claude-sonnet*" | Any claude-sonnet* model from any single provider          |
| "aperture-*/**"    | Any model from a provider whose name starts with aperture- |

* matches any characters within a single path segment (it does not cross /). ** matches zero or more segments.

A grant with no models field is "floating," meaning it applies globally (useful for hooks and quotas that apply regardless of model).

#### Role assignment

Roles determine a user's permission level:

```json
{ "role": "admin" }   // full admin access
{ "role": "user" }    // standard user access
```

## grants (cont. 2)

A role grant controls administrative privileges. The admin role grants access to the admin dashboard and organization-wide data. The chat portal is available to authenticated tailnet users by default unless a matching grant sets enable_portal to false. If multiple role grants match a user, the admin role takes precedence.

#### Connector access

\[Missing snippet: aperture\_mcp\_grant\_deprecation\_note.mdx]

Grant access to connectors using the connectors field, which accepts an array of fully-qualified name (FQN) glob patterns in "connectorID/category/resource" format, and label:<name> patterns that match connectors by label:

```json
{
  "connectors": ["label:system"],         // every connector labeled "system" (the shipped default)
}
```

More specific patterns:

```json
{
  "connectors": [
    "github/proxy",        // proxy access to the "github" HTTP connector
    "docs/tools/*",        // all tools from the "docs" MCP connector
    "snowflake/**",        // everything from "snowflake"
    "aperture/**",         // everything from the built-in "aperture" connector, by ID
    "label:sales",         // every connector labeled "sales", at every category
  ],
}
```

The connectors field uses the same * / ** glob syntax as models. The category segment is one of tools, resources, templates (MCP connectors), or proxy (HTTP connectors). A pattern with an unrecognized category silently never matches, so it grants no access. For the per-category breakdown, refer to the [connectors reference][docs-aperture-connectors-reference].

A label:<name> pattern is matched exactly rather than expanded as a glob, and a match grants the connector at every category and resource. Labels are additive like every other grant, so they widen access and never restrict it. For the label grammar and the reserved system label, refer to [connector labels][docs-aperture-connectors-labels] and [Grant connector access by label][docs-aperture-grant-by-label].
