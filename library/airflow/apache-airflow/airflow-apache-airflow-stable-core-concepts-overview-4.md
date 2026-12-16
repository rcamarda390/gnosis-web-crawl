---
title: "Architecture Overview: Workloads"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/overview.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Architecture Overview: Workloads."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-overview.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-overview-3.md
---

# Architecture Overview

> Source: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/overview.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Architecture Overview: Workloads.

## Workloads

A Dag runs through a series of [Tasks](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-tasks.md), and there are three common types of task you will see:
- [Operators](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-operators.md), predefined tasks that you can string together quickly to build most parts of your Dags.
- [Sensors](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/sensors.html), a special subclass of Operators which are entirely about waiting for an external event to happen.
- A [TaskFlow](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-taskflow.md)-decorated @task, which is a custom Python function packaged up as a Task.

Internally, these are all actually subclasses of Airflow’s BaseOperator, and the concepts of Task and Operator are somewhat interchangeable, but it’s useful to think of them as separate concepts - essentially, Operators and Sensors are templates, and when you call one in a Dag file, you’re making a Task.

## Control Flow

[Dags](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags.md) are designed to be run many times, and multiple runs of them can happen in parallel. Dags are parameterized, always including an interval they are “running for” (the [data interval](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dag-run.html#data-interval)), but with other optional parameters as well.

[Tasks](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-tasks.md) have dependencies declared on each other. You’ll see this in a Dag either using the >> and << operators:

```
first_task >> [second_task, third_task]
fourth_task << third_task

```

Or, with the set_upstream and set_downstream methods:

```
first_task.set_downstream([second_task, third_task])
fourth_task.set_upstream(third_task)

```

These dependencies are what make up the “edges” of the graph, and how Airflow works out which order to run your tasks in. By default, a task will wait for all of its upstream tasks to succeed before it runs, but this can be customized using features like [Branching](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags.md), [LatestOnly](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags.md), and [Trigger Rules](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags.md).

To pass data between tasks you have three options:
- [XComs](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-xcoms.md) (“Cross-communications”), a system where you can have tasks push and pull small bits of metadata.
- Uploading and downloading large files from a storage service (either one you run, or part of a public cloud)
- TaskFlow API automatically passes data between tasks via implicit [XComs](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-xcoms.md)

Airflow sends out Tasks to run on Workers as space becomes available, so there’s no guarantee all the tasks in your Dag will run on the same worker or the same machine.

As you build out your Dags, they are likely to get very complex, so Airflow provides several mechanisms for making this more sustainable, example [TaskGroups](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags.md) let you visually group tasks in the UI.

## Control Flow (cont. 1)

There are also features for letting you easily pre-configure access to a central resource, like a datastore, in the form of [Connections & Hooks](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-authoring-and-scheduling-connections.md), and for limiting concurrency, via [Pools](https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/pools.html).

## User interface

Airflow comes with a user interface that lets you see what Dags and their tasks are doing, trigger runs of Dags, view logs, and do some limited debugging and resolution of problems with your Dags.

It’s generally the best way to see the status of your Airflow installation as a whole, as well as diving into individual Dags to see their layout, the status of each task, and the logs from each task.
