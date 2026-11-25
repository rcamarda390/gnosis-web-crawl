---
title: "Projects: Configuration (cont. 2)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/projects.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Projects: Configuration (cont. 2)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-projects.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-projects-7.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-projects-9.md
---

# Projects

> Source: https://docs.getbifrost.ai/enterprise/projects.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Projects: Configuration (cont. 2).

## Configuration (cont. 2)

> Providers, MCPs, Agents and Relays are read-only views of what the project allows: allowed and blocked models per provider with weights, tools per server plus assigned virtual MCPs with their slug endpoints, and the agents and relays it grants.
>
> ### Managing members
>
> Members lists the roster with each member's tightest cap for spend, tokens and requests. Open membership shows an explanation instead of a roster, since there is none.
>
> Members tab with per-member spend, token and request cap meters
>
> Add Members takes users one at a time, or snapshots a team's current roster as a convenience. Under an equal split the sheet previews what every member's share becomes before and after, at every tier, so a roster change is never a surprise.
>
> Add members sheet with user picker, team snapshot option and equal-share before-and-after preview
>
> Clicking a member opens their usage, grouped project then provider then model. From there, Edit Caps gives that member their own cap on any budget or rate limit the project holds, as an amount or a percentage, with a live preview translating between the two. This is available only under No split.
>
> Edit member caps sheet with amount or percentage unit selectors and live preview
>
> Removing a member takes their caps with them and, under an equal split, redivides the rest.
>
> ### Enabling, expiring and deleting
>
> The Enabled switch is on the list row and in the edit sheet; disabling asks for confirmation, since every request naming the project will be refused. Expiry is a field on the edit sheet.
>
> Deleting a project removes its providers, budgets and the spend recorded against them, and removes its members' access through it. Log rows keep the attribution they already carry.

## Configuration (cont. 3)

> [tab] config.json
>
> Projects can be declared in governance.projects, which is useful for seeding the same set of projects across environments.
>
> ```json theme={null}
> {
>   "governance": {
>     "projects": [
>       {
>         "name": "claude-eval",
>         "description": "Q3 evaluation of Anthropic models",
>         "access_rule": "union",
>         "membership_mode": "explicit",
>         "accounting_mode": "project_only",
>         "split_policy": "equal",
>         "calendar_aligned": true,
>         "budgets": [
>           { "max_limit": 5000, "reset_duration": "1Q" }
>         ],
>         "provider_configs": [
>           {
>             "provider_name": "anthropic",
>             "all_models_allowed": true
>           }
>         ]
>       }
>     ]
>   }
> }
> ```
>
> > [!NOTE]
> >
> > Membership cannot be declared in the file. A project declared here starts with no members, and the schema rejects a members key. Add the roster from the dashboard or the API. Virtual MCPs can be assigned with virtual_mcps, but only by database-assigned id, so a file meant to be portable across environments should leave those to the dashboard or the API too.
>
> Projects are reconciled by name: a name the database does not have is created, and a name it does have is updated only when the declaration has actually changed, so dashboard edits survive until the file changes. Edits keep spend, and a child the file stops declaring is removed. With source_of_truth set to config.json, declarations always overwrite the database and projects the file does not declare are deleted, members included.
>
> For the full field reference and the reconciliation rules, see [config.json governance](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-governance.md).
