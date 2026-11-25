---
title: "Executor: Remote Executors (cont. 1)"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/executor/index.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Executor: Remote Executors (cont. 1)."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-executor.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-executor-3.md
---

# Executor

> Source: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/executor/index.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Executor: Remote Executors (cont. 1).

## Remote Executors (cont. 1)

Examples:
- [KubernetesExecutor](https://airflow.apache.org/docs/apache-airflow-providers-cncf-kubernetes/stable/kubernetes_executor.html)
- [EcsExecutor](https://airflow.apache.org/docs/apache-airflow-providers-amazon/stable/executors/ecs-executor.html)

Note

New Airflow users may assume they need to run a separate executor process using one of the Local or Remote Executors. This is not correct. The executor logic runs inside the scheduler process, and will run the tasks locally or not depending on the executor selected.

## Using Multiple Executors Concurrently

Starting with version 2.10.0, Airflow can now operate with a multi-executor configuration. Each executor has its own set of pros and cons, often they are trade-offs between latency, isolation and compute efficiency among other properties (see here for comparisons of executors). Running multiple executors allows you to make better use of the strengths of all the available executors and avoid their weaknesses. In other words, you can use a specific executor for a specific set of tasks where its particular merits and benefits make the most sense for that use case.

## Configuration

Configuring multiple executors uses the same configuration option (as described here) as single executor use cases, leveraging a comma separated list notation to specify multiple executors.

Note

The first executor in the list (either on its own or along with other executors) will behave the same as it did in pre-2.10.0 releases. In other words, this will be the default executor for the environment. Any Airflow Task or Dag that does not specify a specific executor will use this environment level executor. All other executors in the list will be initialized and ready to run tasks if specified on an Airflow Task or Dag. If you do not specify an executor in this configuration list, it cannot be used to run tasks.

Some examples of valid multiple executor configuration:

```
[core]
executor = LocalExecutor

```

```
[core]
executor = LocalExecutor,CeleryExecutor

```

```
[core]
executor = KubernetesExecutor,my.custom.module.ExecutorClass

```

#### Aliases

To make it easier to specify executors on tasks and Dags, executor configuration supports aliases. You may then use this alias to refer to the executor in your Dags (see below).

Aliases work with both custom executor module paths and built-in core executors:

```
[core]
executor = LocalExecutor,short_name:my.custom.module.ExecutorClass

```

```
[core]
executor = my_local_exec:LocalExecutor,my_celery_exec:CeleryExecutor

```

Aliasing core executors is particularly useful when the same executor is used at both the global and team level when running Multi-Team Airflow, since it allows tasks to explicitly target a specific instance by alias:

```
[core]
executor = global_celery_exec:CeleryExecutor;team1=team_celery_exec:CeleryExecutor

```

Note

## Configuration (cont. 1)

Using two instances of the same Executor class is only supported in multi-team Airflow. For example: Two separate teams can both use the CeleryExecutor but one single team cannot use two instances of the CeleryExecutor. An executor can also be used globally and in teams at the same time. Please see the [Multi-Team Airflow documentation](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/multi-team.html) for more details on this.
