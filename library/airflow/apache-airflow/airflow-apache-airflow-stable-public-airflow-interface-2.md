---
title: "Public Interface for Airflow 3.0+: Using the Public Interface for Dag authors"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/public-airflow-interface.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Public Interface for Airflow 3.0+: Using the Public Interface for Dag authors."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-public-airflow-interface.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-public-airflow-interface-3.md
---

# Public Interface for Airflow 3.0+

> Source: https://airflow.apache.org/docs/apache-airflow/stable/public-airflow-interface.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Public Interface for Airflow 3.0+: Using the Public Interface for Dag authors.

## Using the Public Interface for Dag authors

The primary interface for Dag authors is the airflow.sdk namespace. See the [Task SDK Reference](https://airflow.apache.org/docs/task-sdk/stable/) for comprehensive documentation. This provides a stable, well-defined interface for creating Dags and tasks that is not subject to internal implementation changes. The goal of this change is to decouple Dag authoring from Airflow internals (Scheduler, API Server, etc.), providing a version-agnostic, stable interface for writing and maintaining Dags across Airflow versions.

Key Imports from airflow.sdk:

Classes:
- [airflow.sdk.Asset](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.Asset)
- [airflow.sdk.BaseHook](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.BaseHook)
- [airflow.sdk.BaseNotifier](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.BaseNotifier)
- [airflow.sdk.BaseOperator](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.BaseOperator)
- [airflow.sdk.BaseOperatorLink](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.BaseOperatorLink)
- [airflow.sdk.BaseSensorOperator](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.BaseSensorOperator)
- [airflow.sdk.Connection](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.Connection)
- [airflow.sdk.Context](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.Context)
- [airflow.sdk.DAG](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.DAG)
- [airflow.sdk.EdgeModifier](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.EdgeModifier)
- [airflow.sdk.Label](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.Label)
- [airflow.sdk.ObjectStoragePath](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.ObjectStoragePath)
- [airflow.sdk.Param](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.Param)
- [airflow.sdk.TaskGroup](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.TaskGroup)
- [airflow.sdk.Variable](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.Variable)

## Using the Public Interface for Dag authors (cont. 1)

Decorators and Functions:
- [airflow.sdk.asset()](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.asset)
- [airflow.sdk.dag()](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.dag)
- [airflow.sdk.task()](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.task)
- [airflow.sdk.task_group()](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.task_group)
- [airflow.sdk.setup()](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.setup)
- [airflow.sdk.teardown()](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.teardown)
- [airflow.sdk.result()](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.result)
- [airflow.sdk.chain()](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.chain)
- [airflow.sdk.chain_linear()](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.chain_linear)
- [airflow.sdk.cross_downstream()](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.cross_downstream)
- [airflow.sdk.get_current_context()](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.get_current_context)
- [airflow.sdk.get_parsing_context()](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.get_parsing_context)

See also

API reference for [TaskGroup](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.TaskGroup), [DAG](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.DAG), and task_group

Migration from Airflow 2.x:

For detailed migration instructions from Airflow 2.x to 3.x, including import changes and other breaking changes, see the [Migration Guide](https://airflow.apache.org/docs/apache-airflow/stable/installation/upgrading_to_airflow3.html).

For an exhaustive list of available classes, decorators, and functions, check airflow.sdk.__all__.

All Dags should update imports to use airflow.sdk instead of referencing internal Airflow modules directly. Legacy import paths (e.g., airflow.models.dag.DAG, airflow.decorator.task) are deprecated and will be removed in a future Airflow version.
