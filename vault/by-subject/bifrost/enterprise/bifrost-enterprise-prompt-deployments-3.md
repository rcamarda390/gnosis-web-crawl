---
title: "Prompt Deployments: Creating a deployment (cont. 2)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/prompt-deployments.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Prompt Deployments: Creating a deployment (cont. 2)."
relates_to: ["bifrost-enterprise-prompt-deployments", "bifrost-enterprise-prompt-deployments-2", "bifrost-enterprise-prompt-deployments-4"]
---

# Prompt Deployments

> Source: https://docs.getbifrost.ai/enterprise/prompt-deployments.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Prompt Deployments: Creating a deployment (cont. 2).

## Creating a deployment (cont. 2)

    **Endpoints:**

    | Method | Path | Description |
    | - | - | - |
    | `GET` | `/api/prompt-repo/deployments?prompt_id=<id>` | List deployments. Omit `prompt_id` to list all. |
    | `GET` | `/api/prompt-repo/deployments/{id}` | Fetch one deployment. |
    | `POST` | `/api/prompt-repo/deployments` | Create a deployment. |
    | `PUT` | `/api/prompt-repo/deployments/{id}` | Replace name, description, expression, and distribution. |
    | `DELETE` | `/api/prompt-repo/deployments/{id}` | Delete a deployment. |

    **Errors:**

    | Status | Body | Cause |
    | - | - | - |
    | `400` | `prompt_id is required` / `name is required` | Missing required field. |
    | `400` | `CEL compile error: ...` | The expression does not compile against the available variables. |
    | `400` | `traffic distribution percentages must sum to 100` | Percentages do not total 100. |
    | `400` | `traffic distribution percentage must be between 0 and 100` | An entry is out of range. |
    | `409` | `a deployment with that name already exists` | The name is taken. |
    | `404` | `deployment not found` | Unknown ID, or a prompt outside your [data access control](/enterprise/data-access-control) scope. |
  </Tab>
</Tabs>

***

## Matching rules

Matching rules are [CEL](https://github.com/google/cel-spec) expressions, the same language used by [routing rules](/features/governance/routing). An expression must evaluate to a boolean. These variables are available:

| Variable | Type | Description |
| - | - | - |
| `model` | string | Model on the request, e.g. `gpt-4o`. |
| `provider` | string | Provider on the request, e.g. `openai`. |
| `request_type` | string | Normalized request type, e.g. `chat_completion`, `chat_completion_stream`, `responses`, `text_completion`. Streaming and non-streaming are distinct values. |
| `headers` | map(string, string) | Request headers. Keys are lowercased. |
| `params` | map(string, string) | Query parameters. Keys are lowercased. |
| `tokens_used` | double | Token usage as a percentage of the applicable limit. |
| `request` | double | Request-count usage as a percentage of the applicable limit. |
| `budget_used` | double | Budget usage as a percentage of the applicable limit. |

Examples:

```javascript theme={null}
// Everything for this prompt
true

// One model, non-streaming chat only
model == "gpt-4o" && request_type == "chat_completion"

// Internal callers, identified by a header
headers["x-team"] == "growth"

// Anthropic traffic when the budget is nearly exhausted
provider == "anthropic" && budget_used >= 90.0
```

<Note>
  Header and query-parameter keys are lowercased both when the expression is saved and when it is evaluated, so `headers["X-Team"]` and `headers["x-team"]` behave identically. Values are matched as-is and are case-sensitive.
</Note>

<Warning>
  `tokens_used`, `request`, and `budget_used` are `0.0` unless the [governance](/features/governance/budget-and-limits) plugin is active to supply live usage. Without it, a rule like `budget_used >= 90.0` never matches.
</Warning>

***

## Traffic distribution

The traffic distribution is the weighted split that decides the version once a deployment matches.

* Percentages must sum to **exactly 100**; each entry must be between 0 and 100.
* Each version may appear **at most once** in a distribution.
* Entries at `0%` are excluded from the draw, so you can park a version without removing it.
* The version is chosen by **weighted random selection on every request**.

<Warning>
  Selection is per request and stateless - it is **not** sticky per user, session, or conversation. Two consecutive calls from the same client can land on different versions. If a flow depends on the same version across several turns, pin it explicitly with `x-bf-prompt-version` and leave that traffic out of the deployment's matching rule.
</Warning>

A deployment with **no** traffic distribution is inert: it is skipped during resolution even if its expression would match. Give every deployment a distribution, or delete it.

***
