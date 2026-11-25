---
title: "Projects: Visibility and permissions"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/projects.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Projects: Visibility and permissions."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-projects.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-projects-10.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-projects-12.md
---

# Projects

> Source: https://docs.getbifrost.ai/enterprise/projects.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Projects: Visibility and permissions.

## Visibility and permissions

Two independent controls apply, as they do everywhere in Bifrost Enterprise: RBAC decides what operations a role may perform, and data access control scopes the result set.

The Projects resource carries View, Create, Update and Delete. The dashboard hides what a role cannot do: without Update the enabled switch and edit action are disabled, and without Create the add-members action is unavailable.

Project visibility then follows the caller's data access scope, and projects are unusual in two ways. Membership is a visibility path in its own right, so a user sees projects they created or belong to, where most resources are creator-only. And the roster inside a project is scoped as well as the project row, so two administrators can open the same project and see different member lists and different per-member caps.

| Scope | What the caller sees |
| - | - |
| own-data | Projects they created or belong to, showing only their own membership and caps |
| team-data | The same, plus projects created by or holding team members, with the roster limited to team members |
| all-data | Every project, with every member |

See [Data Access Control](by-subject/bifrost/enterprise/bifrost-enterprise-data-access-control.md) for how scopes are assigned.

## Power users evaluating a new model release with its own budget

Six people from two teams get \$5,000 for the quarter to evaluate a provider nobody personally has access to, without their own budgets being touched.

```json theme={null}
{
  "name": "claude-eval",
  "access_rule": "union",
  "membership_mode": "explicit",
  "accounting_mode": "project_only",
  "split_policy": "equal",
  "calendar_aligned": true,
  "budgets": [{ "max_limit": 5000, "reset_duration": "1Q" }],
  "provider_configs": [
    { "provider_name": "anthropic", "all_models_allowed": true }
  ]
}
```

Extend adds Anthropic to what each member already holds. Project only keeps the spend off their personal, team and customer limits. Equal caps each member near \$833 while the project stops at \$5,000. Add the six members from the Members tab; each one's slice is recalculated as the roster changes.

## A batch job confined to one provider

A CI principal with broad access should only reach OpenAI while running the nightly batch, with that spend reported separately.

```json theme={null}
{
  "name": "nightly-batch",
  "access_rule": "intersect",
  "membership_mode": "open",
  "accounting_mode": "both",
  "split_policy": "none",
  "budgets": [{ "max_limit": 300, "reset_duration": "1d" }],
  "provider_configs": [
    {
      "provider_name": "openai",
      "allowed_models": ["gpt-4o-mini"]
    }
  ]
}
```

Restrict narrows the caller to the intersection, so the job reaches gpt-4o-mini on OpenAI and nothing else however broad its own access is. Both keeps the caller's own caps in force as well. Open membership means the job needs no roster, which also lets it authenticate with a plain virtual key.

## A cost center for one tool

An organisation wants everything done through a particular client capped and reported as one line item, without changing anyone's access.

```json theme={null}
{
  "name": "claude-code",
  "access_rule": "union",
  "membership_mode": "open",
  "accounting_mode": "both",
  "split_policy": "none",
  "calendar_aligned": true,
  "budgets": [{ "max_limit": 5000, "reset_duration": "1M" }]
}
```

No provider or MCP configs, so Extend leaves access exactly as it was and only the ledger and the attribution apply. Open membership means anyone can opt in by sending the header. Configure the client to send x-bf-project-name: claude-code and its spend is capped at \$5,000 a month and reportable on its own.
