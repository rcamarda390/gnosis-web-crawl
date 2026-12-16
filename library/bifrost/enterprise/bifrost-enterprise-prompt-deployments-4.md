---
title: "Prompt Deployments: Confirming which version served a request"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/prompt-deployments.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Prompt Deployments: Confirming which version served a request."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-prompt-deployments.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-prompt-deployments-3.md
---

# Prompt Deployments

> Source: https://docs.getbifrost.ai/enterprise/prompt-deployments.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Prompt Deployments: Confirming which version served a request.

## Confirming which version served a request

When a prompt is resolved, the gateway echoes the decision on the response:

| Header | Description |
| - | - |
| bf-resolved-prompt-id | The prompt that was injected. |
| bf-resolved-prompt-version | The version number that was selected. 0 means the prompt's latest committed version was used. |

These are the fastest way to verify a split is behaving - send a batch of identical requests and count the versions that come back.

## Ordering and overlap

Deployments for a prompt are evaluated newest-first, and the first match wins. Two consequences are worth planning around:

* A newly created deployment takes precedence over older ones whose rules overlap with it.
* A catch-all deployment (true, or an empty expression) shadows every deployment created before it. Create catch-alls first, narrow rules after.

## Permissions and visibility

Deployments are governed by the PromptDeploymentStrategy [RBAC](by-subject/bifrost/enterprise/bifrost-enterprise-rbac.md) resource, with Create, View, Update, and Delete operations. In the default roles:

| Role | Permissions |
| - | - |
| Admin | Create, View, Update, Delete |
| Developer | Create, View, Update, Delete |
| Viewer | View |

[Data access control](by-subject/bifrost/enterprise/bifrost-enterprise-data-access-control.md) scope is inherited from the parent prompt: a deployment attached to a prompt outside your scope is not listed, and fetching it by ID returns 404.

## Clustering

In a [cluster](by-subject/bifrost/enterprise/bifrost-enterprise-clustering.md), every create, update, and delete reloads the local deployment cache, gossips to the other nodes under the prompt_deployment entity type, and notifies connected UI clients. CEL expressions are compiled once at cache load, so matching stays off the request path.

## Troubleshooting

### My deployment never serves its new version

Symptom: bf-resolved-prompt-version always comes back as the old version, or as 0.
Causes: the deployment has no traffic distribution; a newer deployment with an overlapping rule is matching first; or the expression does not match the request.
Fix: confirm the distribution totals 100%, check whether a more recently created deployment shadows this one, and simplify the expression to true temporarily to confirm the rest of the path works.

### Saving the deployment returns a CEL compile error

Symptom: 400 CEL compile error: undeclared reference to '<field>'.
Cause: the expression references a variable that is not in the deployment CEL environment.
Fix: rewrite the rule using the variables listed under Matching rules.

### Versions alternate between requests from the same user

Symptom: a multi-turn conversation gets different prompt versions on different turns.
Cause: weighted selection is per request and not sticky.
Fix: pin the version with x-bf-prompt-version for those requests, and exclude them from the deployment's matching rule.

### Budget or usage rules never match

Symptom: a rule on budget_used, tokens_used, or request never fires.
Cause: governance is not supplying usage data, so all three evaluate to 0.0.
Fix: enable the governance plugin and configure budgets or rate limits for the provider and model in question.

## Next steps

* [Prompt Repository](by-subject/bifrost/features/bifrost-features-prompt-repository-playground.md) - author prompts, commit versions, and find a prompt's ID.
* [Prompts plugin](by-subject/bifrost/features/bifrost-features-prompt-repository-prompts-plugin.md) - how committed versions are injected into requests, and the header contract.
* [Routing rules](by-subject/bifrost/features/bifrost-features-governance-routing.md) - the same CEL builder applied to provider and model selection.
* [RBAC](by-subject/bifrost/enterprise/bifrost-enterprise-rbac.md) - grant or restrict deployment management per role.
