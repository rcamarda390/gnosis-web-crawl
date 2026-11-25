---
title: "Public Interface for Airflow 3.0+: Dags"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/public-airflow-interface.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Public Interface for Airflow 3.0+: Dags."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-public-airflow-interface.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-public-airflow-interface-2.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-public-airflow-interface-4.md
---

# Public Interface for Airflow 3.0+

> Source: https://airflow.apache.org/docs/apache-airflow/stable/public-airflow-interface.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Public Interface for Airflow 3.0+: Dags.

## Dags

The Dag is Airflow’s core entity that represents a recurring workflow. You can create a Dag by instantiating the [DAG](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.DAG) class in your Dag file. Dags can also have parameters specified via [Param](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.Param) class.

The recommended way to create Dags is using the [dag()](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.dag) decorator from the airflow.sdk namespace.

Airflow has a set of example Dags that you can use to learn how to write Dags

You can read more about Dags in [Dags](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags.md).

References for the modules used in Dags are here:

Note

The airflow.sdk namespace provides the primary interface for Dag authors. For detailed API documentation, see the [Task SDK Reference](https://airflow.apache.org/docs/task-sdk/stable/).

Note

The DagBag class is used internally by Airflow for loading Dags from files and folders. Dag authors should use the [DAG](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.DAG) class from the airflow.sdk namespace instead.

Note

The DagRun class is used internally by Airflow for Dag run management. Dag authors should access Dag run information through the Task Context via [get_current_context()](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.get_current_context) or use the DagRunProtocol interface.

## Operators

The base classes [BaseOperator](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.BaseOperator) and [BaseSensorOperator](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.BaseSensorOperator) are public and may be extended to make new operators.

The base class for new operators is [BaseOperator](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.BaseOperator) from the airflow.sdk namespace.

Subclasses of BaseOperator which are published in Apache Airflow are public in behavior but not in structure. That is to say, the Operator’s parameters and behavior is governed by semver but the methods are subject to change at any time.

## Task Instances

Task instances are the individual runs of a single task in a Dag (in a Dag Run). Task instances are accessed through the Task Context via [get_current_context()](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.get_current_context). Direct database access is not possible.

Note

Task Context is part of the airflow.sdk namespace. For detailed API documentation, see the [Task SDK Reference](https://airflow.apache.org/docs/task-sdk/stable/).

## Task Instance Keys

Task instance keys are unique identifiers of task instances in a Dag (in a Dag Run). A key is a tuple that consists of dag_id, task_id, run_id, try_number, and map_index.

Direct access to task instance keys via the TaskInstance model is no longer allowed from task code. Instead, use the Task Context via [get_current_context()](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.get_current_context) to access task instance information.

Example of accessing task instance information through Task Context:

```
from airflow.sdk import get_current_context

def my_task():
    context = get_current_context()
    ti = context["ti"]

    dag_id = ti.dag_id
    task_id = ti.task_id
    run_id = ti.run_id
    try_number = ti.try_number
    map_index = ti.map_index

    print(f"Task: {dag_id}.{task_id}, Run: {run_id}, Try: {try_number}, Map Index: {map_index}")

```

Note

The TaskInstanceKey class is used internally by Airflow for identifying task instances. Dag authors should access task instance information through the Task Context via [get_current_context()](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.get_current_context) instead.

## Hooks

Hooks are interfaces to external platforms and databases, implementing a common interface when possible and acting as building blocks for operators. All hooks are derived from BaseHook.

Airflow has a set of Hooks that are considered public. You are free to extend their functionality by extending them:
