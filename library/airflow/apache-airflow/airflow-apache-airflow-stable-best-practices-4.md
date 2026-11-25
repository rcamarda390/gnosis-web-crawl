---
title: "Best Practices: Example"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Best Practices: Example."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices-3.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices-5.md
---

# Best Practices

> Source: https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Best Practices: Example.

## Example

Given a legacy Dag defined as:

```
from airflow import dag
from airflow.datasets import Dataset
from airflow.sensors.filesystem import FileSensor

@dag()
def legacy_dag():
    FileSensor(task_id="wait_for_file", filepath="/tmp/test_file")

```

Running ruff will produce:

```
dags/legacy_dag.py:7:2: AIR301 Dag should have an explicit schedule argument
dags/legacy_dag.py:12:6: AIR302 schedule_interval is removed in Airflow 3.0
dags/legacy_dag.py:17:15: AIR302 airflow.datasets.Dataset is removed in Airflow 3.0
dags/legacy_dag.py:19:5: AIR303 airflow.sensors.filesystem.FileSensor is moved into ``standard`` provider in Airflow 3.0

```

By integrating ruff into your development workflow, you can proactively address deprecations and maintain code quality, facilitating smoother transitions between Airflow versions.

## Static Type Checking for Dags

If you type-check your Dags with mypy, the optional [apache-airflow-mypy](https://pypi.org/project/apache-airflow-mypy/) plugins give accurate results for Airflow-specific patterns such as typed decorators and operator outputs. See [Static Type Checking for Dags](https://airflow.apache.org/docs/apache-airflow/stable/howto/static-type-checking.html) for installation and configuration.

## Dynamic Dag Generation

Sometimes writing Dags manually isn’t practical. Maybe you have a lot of Dags that do similar things with just a parameter changing between them. Or maybe you need a set of Dags to load tables, but don’t want to manually update Dags every time those tables change. In these and other cases, it can be more useful to dynamically generate Dags.

Avoiding excessive processing at the top level code described in the previous chapter is especially important in case of dynamic Dag configuration, which can be configured essentially in one of those ways:
- via [environment variables](https://wiki.archlinux.org/title/environment_variables) (not to be mistaken with the [Airflow Variables](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-variables.md))
- via externally provided, generated Python code, containing meta-data in the Dag folder
- via externally provided, generated configuration meta-data file in the Dag folder

Some cases of dynamic Dag generation are described in the [Dynamic Dag Generation](https://airflow.apache.org/docs/apache-airflow/stable/howto/dynamic-dag-generation.html) section.

## Airflow Variables

Using Airflow Variables yields network calls and database access, so their usage in top-level Python code for Dags should be avoided as much as possible, as mentioned in the previous chapter, Top level Python Code. If Airflow Variables must be used in top-level Dag code, then their impact on Dag parsing can be mitigated by [enabling the experimental cache](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-secrets-use-cache), configured with a sensible [ttl](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-secrets-cache-ttl-seconds).

You can use the Airflow Variables freely inside the execute() methods of the operators, but you can also pass the Airflow Variables to the existing operators via Jinja template, which will delay reading the value until the task execution.

The template syntax to do this is:

```
{{ var.value.<variable_name> }}

```

or if you need to deserialize a json object from the variable :

```
{{ var.json.<variable_name> }}

```

In top-level code, variables using jinja templates do not produce a request until a task is running, whereas, Variable.get() produces a request every time the Dag file is parsed by the Dag processor if caching is not enabled. Using Variable.get() without [enabling caching](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-secrets-use-cache) will lead to suboptimal performance in the Dag file processing. In some cases this can cause the Dag file to timeout before it is fully parsed.

Bad example:
