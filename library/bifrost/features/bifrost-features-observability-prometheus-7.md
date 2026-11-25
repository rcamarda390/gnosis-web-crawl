---
title: "Prometheus: Default Labels"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/prometheus.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Prometheus: Default Labels."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-prometheus.md
  - by-subject/bifrost/features/bifrost-features-observability-prometheus-6.md
  - by-subject/bifrost/features/bifrost-features-observability-prometheus-8.md
---

# Prometheus

> Source: https://docs.getbifrost.ai/features/observability/prometheus.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Prometheus: Default Labels.

## Default Labels

Most request-level Bifrost LLM metrics include these labels (the bifrost_key_rotation_events_total counter is an exception — see Key Rotation Events below for its narrower label set):

* provider - LLM provider name
* model - Model identifier
* alias - Alias resolved to this model (empty if none)
* method - Request type (chat, completion, embedding, etc.)
* app - Calling client classified from the User-Agent (Claude Code, Cursor, Codex CLI, Cline, Windsurf, ..., API, or Other); empty when no User-Agent was sent
* virtual_key_id / virtual_key_name - Virtual key identifiers
* routing_engine_used - Comma-separated list of routing engines that contributed to the decision (e.g. governance, routing-rule, loadbalancing, model-catalog, core). core is emitted when the Bifrost orchestrator itself makes a routing decision — fallback transitions or retry transitions.
* routing_rule_id / routing_rule_name - Routing rule that matched the request
* complexity_tier - Complexity tier used for routing (SIMPLE / MEDIUM / COMPLEX); empty when no routing rule referenced complexity_tier
* complexity_mechanism - How the effective complexity tier was determined (semantic, decision, llm, session, or skipped when no tier was produced). Semantic similarity is not a label because it has unbounded cardinality; it remains available in request logs and trace attributes. Decision-model confidence is recorded in the routing decision log
* selected_key_id / selected_key_name - API key that successfully served the request ("" when all attempts failed)
* fallback_index - Fallback position
* team_id / team_name - Team identifiers (empty when governance is not used)
* customer_id / customer_name - Customer identifiers (empty when governance is not used)
* project_id / project_name - Project the request was scoped to (empty when the request named no project). A request is scoped to at most one project, so these stay singular where team and customer identifiers can fan out

## Default Labels (cont. 1)

user_id / user_name are not included by default — see User Labels.

Stored-prompt attribution (prompt_id, prompt_name, prompt_version) is not a Prometheus label. A prompt mints a new version on every edit and versions are never pruned, so the label would grow series without bound. It is available on traces and in the Datadog, Splunk and BigQuery connectors.

> [!NOTE]
>
> v1.5.0-prerelease4+: selected_key_id / selected_key_name are only populated when the request succeeds. On final errors both are empty — use the attempt_trail log field to see which keys were tried.

## User Labels

user_id and user_name identify the end user a request was made on behalf of. They are available on every other observability surface — BigQuery columns, Splunk event fields, Datadog tags, span attributes — but are off by default on Prometheus metrics.

Enable them with the telemetry plugin's user_labels_enabled config field, or toggle User labels on the pull-based tab of the Observability → Prometheus page in the UI.

```json theme={null}
{
  "plugins": [
    {
      "name": "telemetry",
      "enabled": true,
      "config": {
        "user_labels_enabled": true
      }
    }
  ]
}
```

> [!NOTE]
>
> Values are populated by the enterprise auth middleware that resolves the calling user. On an OSS build with no user resolution, the labels are present but empty.
