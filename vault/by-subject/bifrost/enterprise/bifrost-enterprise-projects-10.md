---
title: "Projects: Configuration (cont. 7)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/projects.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Projects: Configuration (cont. 7)."
relates_to: ["bifrost-enterprise-projects", "bifrost-enterprise-projects-9", "bifrost-enterprise-projects-11"]
---

# Projects

> Source: https://docs.getbifrost.ai/enterprise/projects.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Projects: Configuration (cont. 7).

## Configuration (cont. 7)

    Every field is optional and read-then-patch: a field you omit is left alone, while an explicit `null` clears it. Child lists are matched by id, so restate the ids you read to update them and leave out the ones you want removed. Adding `"reset_budget_usage": true` clears recorded spend on the budgets the edit restates, along with each member's slice of them.

    ```bash theme={null}
    curl -X PUT "$BIFROST_URL/api/governance/projects/$PROJECT_ID" \
      -H "Authorization: Bearer $TOKEN" \
      -H "Content-Type: application/json" \
      -d '{ "accounting_mode": "both", "is_active": false }'
    ```

    ### Delete a project

    ```bash theme={null}
    curl -X DELETE "$BIFROST_URL/api/governance/projects/$PROJECT_ID" \
      -H "Authorization: Bearer $TOKEN"
    ```

    Members are removed with the project.

    For every endpoint, body shape and error code, see the **Projects** section of the [API Reference](/api-reference).
  </Tab>
</Tabs>

***

## Attribution and reporting

Every request scoped to a project carries it through the whole observability stack, using the resolved project rather than the header the caller sent.

**Logs.** Both request logs and MCP tool logs record the project's id and name. The logs list filters on projects from the sidebar and has a **Project** column, hidden by default and enabled from the column picker. A log's detail view links back to a filtered list for that project. The project filter section hides itself entirely until at least one project has appeared in your logs.

**Analytics.** `project` is a ranking dimension and the dashboard has a **Project Rankings** tab, alongside cost, token and latency histograms by project. Requests carrying no project are reported under an **Unassigned** bucket rather than dropped, so the totals reconcile with real traffic and you can see how much of your spend is attributed.

**Traces and metrics.** Spans carry `bifrost.project.id` and `bifrost.project.name`. Prometheus and OpenTelemetry metrics carry `project_id` and `project_name` labels on both request and MCP metrics. Because a request is scoped to at most one project, these are always scalar; there is no plural form as there is for teams and customers.

**Warehouse exports.** BigQuery carries `project_id` and `project_name` columns, and the Datadog and Splunk exporters carry them as tags and attributes.

***

## Visibility and permissions

Two independent controls apply, as they do everywhere in Bifrost Enterprise: RBAC decides **what operations** a role may perform, and data access control scopes **the result set**.

The `Projects` resource carries `View`, `Create`, `Update` and `Delete`. The dashboard hides what a role cannot do: without `Update` the enabled switch and edit action are disabled, and without `Create` the add-members action is unavailable.

Project visibility then follows the caller's data access scope, and projects are unusual in two ways. Membership is a visibility path in its own right, so a user sees projects they created **or belong to**, where most resources are creator-only. And the roster inside a project is scoped as well as the project row, so two administrators can open the same project and see different member lists and different per-member caps.

| Scope | What the caller sees |
| - | - |
| `own-data` | Projects they created or belong to, showing only their own membership and caps |
| `team-data` | The same, plus projects created by or holding team members, with the roster limited to team members |
| `all-data` | Every project, with every member |

See [Data Access Control](/enterprise/data-access-control) for how scopes are assigned.

***
