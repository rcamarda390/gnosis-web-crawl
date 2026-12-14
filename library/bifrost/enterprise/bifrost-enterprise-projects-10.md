---
title: "Projects: Configuration (cont. 6)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/projects.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Projects: Configuration (cont. 6)."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-projects.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-projects-9.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-projects-11.md
---

# Projects

> Source: https://docs.getbifrost.ai/enterprise/projects.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Projects: Configuration (cont. 6).

## Configuration (cont. 6)

>   -H "Content-Type: application/json" \
>   -d '{ "accounting_mode": "both", "is_active": false }'
> ```
>
> ### Delete a project
>
> ```bash theme={null}
> curl -X DELETE "$BIFROST_URL/api/governance/projects/$PROJECT_ID" \
>   -H "Authorization: Bearer $TOKEN"
> ```
>
> Members are removed with the project.
>
> For every endpoint, body shape and error code, see the Projects section of the [API Reference](https://docs.getbifrost.ai/api-reference/projects/list-projects.md).

## Attribution and reporting

Every request scoped to a project carries it through the whole observability stack, using the resolved project rather than the header the caller sent.

Logs. Both request logs and MCP tool logs record the project's id and name. The logs list filters on projects from the sidebar and has a Project column, hidden by default and enabled from the column picker. A log's detail view links back to a filtered list for that project. The project filter section hides itself entirely until at least one project has appeared in your logs.

Analytics. project is a ranking dimension and the dashboard has a Project Rankings tab, alongside cost, token and latency histograms by project. Requests carrying no project are reported under an Unassigned bucket rather than dropped, so the totals reconcile with real traffic and you can see how much of your spend is attributed.

Traces and metrics. Spans carry bifrost.project.id and bifrost.project.name. Prometheus and OpenTelemetry metrics carry project_id and project_name labels on both request and MCP metrics. Because a request is scoped to at most one project, these are always scalar; there is no plural form as there is for teams and customers.

Warehouse exports. BigQuery carries project_id and project_name columns, and the Datadog and Splunk exporters carry them as tags and attributes.

## Content logging

A project can decide whether the content of the requests scoped to it is stored, and its decision overrides the caller's virtual key. Set it with Content logging in the project's editor, disable_content_logging in the API, or governance.projects[].disable_content_logging in config.json.

| Setting | The project's traffic |
| - | - |
| Inherit from virtual key (omitted or null) | Follows the caller's virtual key, or the gateway-wide client.disable_content_logging when the key has no setting or the caller has no key |
| Off for this project (true) | Content is kept out of the log store and stripped from observability connector export, even when the caller's key turns content on |
| On for this project (false) | Content is stored in the log store, even when the caller's key or the gateway setting turns it off. A key's connector stripping is lifted, and each connector follows its own setting |

The decision applies to every request the project admits. The x-bf-disable-content-logging header still overrides it for a single request while per-request overrides are allowed. A request that names no project is unaffected.

```bash theme={null}
curl -X PUT "$BIFROST_URL/api/governance/projects/$PROJECT_ID" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{ "disable_content_logging": true }'

# Clear the decision back to inherit
curl -X PUT "$BIFROST_URL/api/governance/projects/$PROJECT_ID" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{ "disable_content_logging": null }'
```

See [Content Logging](by-subject/bifrost/features/bifrost-features-observability-content-logging.md) for how the gateway, virtual key, project, header and connector settings compose.
