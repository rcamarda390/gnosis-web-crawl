---
title: "Aperture configuration reference: grants (cont. 3)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: grants (cont. 3)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-9.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-11.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: grants (cont. 3).

## grants (cont. 3)

> Note:
>
> The mcp_tools, mcp_resources, and mcp_templates fields are deprecated. They still work for backward compatibility, but new configurations should use the connectors field instead.

#### More capability fields

Each capability object in the tailscale.com/cap/aperture array can also include these fields:

## grants (cont. 4)

| Field                          | Type       | Description                                                                                                                                                                                                                                                                                                                          |
| ------------------------------ | ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| connectors                   | []string | Array of FQN glob patterns for connector access (for example, ["aperture/"], ["github/proxy"]). Uses the same * /  glob syntax as models. Also accepts label:<name>` patterns, which match connectors by [label][docs-aperture-connectors-labels] and are compared exactly rather than expanded as globs.             |
| skills                       | []string | Skills the matched users can discover in the skills library. Patterns are <source-id>/<skill-name>:  for every skill, <source-id>/ for one source, or label:<label>` for every source with that label. Grants only add visibility. Refer to [Manage skills][docs-aperture-manage-skills].                                 |
| enable_skill_authoring       | bool       | Lets users create, import, and edit personal skills. On by default. Set to false to turn it off for a grant. An explicit true wins over a false in another grant, and admins always keep skill authoring.                                                                                                                      |

## grants (cont. 5)

| Field                          | Type       | Description                                                                                                                                                                                                                                                                                                                          |
| ------------------------------ | ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| add_headers                  | array      | Custom headers prepended to upstream requests when this grant matches. Each entry uses "Header-Name: value" format. Aperture redacts the values of these headers in stored captures and S3 exports.                                                                                                                                |
| filterable_headers           | array      | Indexed header names from database.headers.filterable that matched users can use as filters on supported admin dashboard pages. Use ["*"] to grant every configured filterable header. Admins also need this grant. Edit it under Header filter grants on Administration > Reporting at /admin/settings/reporting. |
| enable_portal                | bool       | Controls access to the web portal. Access is available by default. Set to false to disable it for a grant. An explicit true wins over a broader opt-out, and admins always retain portal access.                                                                                                                                 |
