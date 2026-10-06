---
title: "Projects: Power users evaluating a new model release with its own budget"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/projects.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Projects: Power users evaluating a new model release with its own budget."
relates_to: ["bifrost-enterprise-projects", "bifrost-enterprise-projects-10"]
---

# Projects

> Source: https://docs.getbifrost.ai/enterprise/projects.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Projects: Power users evaluating a new model release with its own budget.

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

**Extend** adds Anthropic to what each member already holds. **Project only** keeps the spend off their personal, team and customer limits. **Equal** caps each member near \$833 while the project stops at \$5,000. Add the six members from the Members tab; each one's slice is recalculated as the roster changes.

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

**Restrict** narrows the caller to the intersection, so the job reaches `gpt-4o-mini` on OpenAI and nothing else however broad its own access is. **Both** keeps the caller's own caps in force as well. Open membership means the job needs no roster, which also lets it authenticate with a plain virtual key.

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

No provider or MCP configs, so **Extend** leaves access exactly as it was and only the ledger and the attribution apply. Open membership means anyone can opt in by sending the header. Configure the client to send `x-bf-project-name: claude-code` and its spend is capped at \$5,000 a month and reportable on its own.

***

## Next steps

* **[Access Profiles](/enterprise/access-profiles)** - the policy container for access that belongs to a person rather than to a piece of work
* **[Data Access Control](/enterprise/data-access-control)** - how project and roster visibility is scoped per role
* **[RBAC](/enterprise/rbac)** - assigning the `Projects` permissions
* **[Budgets and Limits](/features/governance/budget-and-limits)** - reset windows, fiscal quarters and how cluster-wide accounting works
* **[Model Limits](/features/governance/model-limits)** - per-model caps and the scope system
* **[Virtual Keys](/features/governance/virtual-keys)** - the credential a project composes with
* **[config.json governance](/deployment-guides/config-json/governance#projects)** - the full declarative field reference

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
