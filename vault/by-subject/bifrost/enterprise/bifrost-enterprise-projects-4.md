---
title: "Projects: Access rules"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/projects.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Projects: Access rules."
relates_to: ["bifrost-enterprise-projects", "bifrost-enterprise-projects-3", "bifrost-enterprise-projects-5"]
---

# Projects

> Source: https://docs.getbifrost.ai/enterprise/projects.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Projects: Access rules.

## Access rules

`access_rule` decides how the project's own access composes with what the caller already holds. It is **required**, it applies uniformly to providers, models, key ids and MCP tools, and there is no per-resource variant.

* **`intersect`** (Restrict) permits only what the caller **and** the project both allow.
* **`union`** (Extend) permits everything the caller already had **plus** what the project adds.

<Warning>
  Under `intersect`, a project with no provider configs permits nothing at all: the intersection of "everything the caller holds" and "nothing" is empty, and every request naming it is refused. If you want a project that only attributes and caps spend, either use `union`, or give it the provider configs you intend to allow. The dashboard flags this state as **Permits Nothing** on the project list.
</Warning>

Under `union`, a project with no provider or MCP configs leaves access untouched. That is the cost-center shape: the ledger and the attribution apply, the access rule changes nothing.

Two details worth knowing. Provider **weights** do not compose, because two preferences have no meaningful intersection; where the project states a weight it wins as the more specific context, and otherwise the caller's stands. And an unrecognised access rule permits nothing, since `union` is the mode that can widen a request and an unknown value must never be read as that.

## Accounting modes

`accounting_mode` decides whose ledgers a request draws from. The deployment's own global caps always apply: no accounting mode buys a request past them.

| Mode | Project's budgets and rate limits | Member shares | Caller's own key, profile, team, customer | Deployment globals |
| - | - | - | - | - |
| `both` (default) | Charged | Charged | Charged | Charged |
| `project_only` | Charged | Charged | Not consulted | Charged |
| User only (`principal_only`) | Not consulted | Not consulted | Charged | Charged |

**`both`** enforces everything. A request has to fit inside the project's caps *and* the caller's own.

**`project_only`** takes the request off everything the caller funds, including their per-model budgets and the teams and business units above them. Use it when an initiative's spend genuinely should not count against the people doing the work, as in the evaluation example.

**User only** is pure attribution: the project keeps its caps on record but checks and charges none of them, so the request is capped only by the caller and by the deployment. The project's own Overview tab says so explicitly while this mode is set, because a funded project that charges nothing is otherwise a confusing thing to look at.

A scoped request whose caller holds no permit at all is refused under `both` and User only: those modes say the caller's money moves, and there is nothing to take it from.

***

## Provider and model access

A project holds at most one configuration per provider. Each one carries:

| Field | Meaning |
| - | - |
| `provider_name` | The provider this configuration allows |
| `all_models_allowed` | Allows every model the provider offers |
| `allowed_models` | An allowlist; `["*"]` means all models. An entry starting with `regex:` is an RE2 pattern matched against the whole model name, case-insensitively |
| `blacklisted_models` | A denylist, which wins over the allowlist. `regex:` entries work the same way |
| `key_ids` | Which provider keys may serve it; `["*"]` means all, and an empty list means none |
| `weight` | Load-balancing preference for this provider inside the project |
| `budgets`, `rate_limit` | Money for this provider specifically |
| `model_budgets` | Money for individual models under this provider |

A list may not mix a wildcard with named entries: `["*", "gpt-4o"]` is refused rather than interpreted. Key ids are validated when you save, and a key that does not exist or belongs to a different provider is rejected. A provider may carry up to 100 per-model budgets, each naming a concrete model; the `*` tier belongs on the provider configuration itself.
