---
title: "What is Airflow®?"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/index.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-10-12"
task: "Use What is Airflow®?."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-2.md
---

# What is Airflow®?

> Source: https://airflow.apache.org/docs/apache-airflow/stable/index.html · Verified against: airflow.apache.org stable Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use What is Airflow®?.

[Apache Airflow®](https://github.com/apache/airflow) is an open-source platform for developing, scheduling, and monitoring workflows, such as traditional time based or event-triggered batch-oriented data pipelines, machine learning, model training, and agentic or LLM-based workloads. Airflow’s extensible Python framework enables you to build workflows connecting with virtually any technology, with a growing set of providers for orchestrating AI and agentic tools alongside the rest of your pipeline. A web-based UI helps you visualize, manage, and debug your workflows. You can run Airflow in a variety of configurations — from a single process on your laptop to a distributed system capable of handling massive workloads.

## Workflows as code

Airflow workflows are defined entirely in Python. This “workflows as code” approach brings several advantages:
- Dynamic: Pipelines are defined in code, enabling dynamic Dag generation and parameterization.
- Extensible: The Airflow framework includes a wide range of built-in operators and can be extended to fit your needs.
- Flexible: Airflow leverages the [Jinja](https://jinja.palletsprojects.com) templating engine, allowing rich customizations.

## Task SDK

For Airflow Task SDK, see the standalone reference & tutorial site:

[Apache Airflow Task SDK](https://airflow.apache.org/docs/task-sdk/stable/index.html)

## Dags

A Dag is a model that encapsulates everything needed to execute a workflow. Some Dag attributes include the following:
- Schedule: When the workflow should run.
- Tasks: [tasks](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-tasks.md) are discrete units of work that are run on workers.
- Task Dependencies: The order and conditions under which [tasks](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-tasks.md) execute.
- Callbacks: Actions to take when the entire workflow completes.
- Additional Parameters: And many other operational details.

Let’s look at a code snippet that defines a simple Dag:

```
from datetime import datetime

from airflow.sdk import DAG, task
from airflow.providers.standard.operators.bash import BashOperator

# A Dag represents a workflow, a collection of tasks
with DAG(dag_id="demo", start_date=datetime(2022, 1, 1), schedule="0 0 * * *"):
    # Tasks can be defined by instantiating operators
    hello = BashOperator(task_id="hello", bash_command="echo hello")

    # Tasks can be also defined with decorators (Airflow Taskflow syntax)
    @task.bash
    def airflow():
        return "echo airflow"

    @task
    def world():
        print("world")

    # Set dependencies between tasks
    hello >> airflow() >> world()

```

Here you see:
- A Dag named "demo", scheduled to run daily starting on January 1st, 2022. A Dag is how Airflow represents a workflow.
- Two Bash tasks: to run a shell script, one using a BashOperator and another using the @task.bash decorator.
- One Python task: to run a Python function using the @task decorator.
- The >> operator defines a dependency between the two tasks and controls execution order.

Airflow parses the script, schedules the tasks, and executes them in the defined order. The status of the "demo" Dag is displayed in the web interface:

## Dags (cont. 1)

This example uses a simple Bash command and Python function, but Airflow tasks can run virtually any code. You might use tasks to run a Spark job, move files between storage buckets, or send a notification email. Here’s what that same Dag looks like over time, with multiple runs:

Each column in the grid represents a single Dag run. While the graph and grid views are most commonly used, Airflow provides several other views to help you monitor and troubleshoot workflows — such as the Dag Overview view:

Note

The term “DAG” comes from the mathematical concept “directed acyclic graph”, but the meaning in Airflow has evolved well beyond just the literal data structure associated with the mathematical DAG concept. Therefore it was decided to use the term Dag in Airflow.
