---
title: "UI Overview: Asset Views"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/ui.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use UI Overview: Asset Views."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-ui.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-ui-3.md
---

# UI Overview

> Source: https://airflow.apache.org/docs/apache-airflow/stable/ui.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use UI Overview: Asset Views.

## Asset Views

The Assets section provides a dedicated interface to monitor and debug asset-centric workflows. Assets represent logical data units—such as files, tables, or models—that tasks can produce or consume. Airflow tracks these dependencies and provides visualizations to better understand their orchestration.

### Asset List

The Asset List shows all known assets, grouped by name. For each asset, you can see:
- The group the asset belongs to (if any)
- The Dags that consume the asset
- The tasks that produce the asset

Hovering over a count of Dags or tasks shows a tooltip with the full list of producers or consumers.

   Dark

     Light

Clicking on the link takes you to the Asset Graph View.

### Asset Graph View

The Asset Graph View shows the asset in context, including upstream producers and downstream consumers. You can use this view to:
- Understand asset lineage and the Dags involved
- Trigger asset events manually
- View recent asset events and the Dag runs they triggered

   Dark

     Light

### Graph Overlays in Dag View

When a Dag contains asset-producing or asset-consuming tasks, you can enable asset overlays on the Dag Graph view. Toggle the switches next to each asset to:
- See how assets flow between Dags
- Inspect asset-triggered dependencies

Two graph modes are available:
- All Dag Dependencies: Shows all Dag-to-Dag and task-level connections

   Dark

     Light

- External Conditions: Shows only Dags triggered via asset events

   Dark

     Light

## Admin Views

The Admin tab provides system-level tools for configuring and extending Airflow. These views are primarily intended for administrators and platform operators responsible for deployment, integration, and performance tuning.

Key pages include:
- Variables – Store key-value pairs accessible from Dags. Variables can be used to manage environment-specific parameters or secrets.
- Connections – Define connection URIs to external systems such as databases, cloud services, or APIs. These are consumed by Airflow operators and hooks.
- Pools – Control resource allocation by limiting the number of concurrently running tasks assigned to a named pool. Useful for managing contention or quota-constrained systems.
- Providers – View installed provider packages (e.g., apache-airflow-providers-google), including available hooks, sensors, and operators. This is helpful for verifying provider versions or troubleshooting import errors.
- Plugins – Inspect registered Airflow plugins that extend the platform via custom operators, macros, or UI elements.
- Config – View the full effective Airflow configuration as parsed from airflow.cfg, environment variables, or overridden defaults. This can help debug issues related to scheduler behavior, secrets backends, and more.

Note

The Admin tab is only visible to users with appropriate RBAC permissions.
