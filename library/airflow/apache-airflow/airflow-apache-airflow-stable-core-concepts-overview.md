---
title: "Architecture Overview"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/overview.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Architecture Overview."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-overview-2.md
---

# Architecture Overview

> Source: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/overview.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Architecture Overview.

Airflow is a platform that lets you build and run workflows. A workflow is represented as a [Dag](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags.md) (a Directed Acyclic Graph), and contains individual pieces of work called [Tasks](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-tasks.md), arranged with dependencies and data flows taken into account.

A Dag specifies the dependencies between tasks, which defines the order in which to execute the tasks. Tasks describe what to do, be it fetching data, running analysis, triggering other systems, or more.

Airflow itself is agnostic to what you’re running - it will happily orchestrate and run anything, either with high-level support from one of our providers, or directly as a command using the shell or Python [Operators](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-operators.md).

## Airflow components

Airflow’s architecture consists of multiple components. The following sections describe each component’s function and whether they’re required for a bare-minimum Airflow installation, or an optional component to achieve better Airflow extensibility, performance, and scalability.

## Required components

A minimal Airflow installation consists of the following components:
- A [scheduler](https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/scheduler.html), which handles both triggering scheduled workflows, and submitting [Tasks](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-tasks.md) to the executor to run. The [executor](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-executor.md), is a configuration property of the scheduler, not a separate component and runs within the scheduler process. There are several executors available out of the box, and you can also write your own.
- A Dag processor, which parses Dag files from a Dag bundle and serializes them into the metadata database. More about processing Dag files can be found in [Dag File Processing](https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/dagfile-processing.html)
- A Dag bundle, which is configured for the Dag processor to parse Dag files from and allow workers to access the correct version of the Dag file. By default, this is a local folder on disk. More about Dag bundles can be found in [Dag Bundles](https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/dag-bundles.html)
- An API Server, which serves the REST API and presents a user interface to inspect, trigger and debug the behaviour of Dags and tasks. The API server is also used by tasks using the task SDK to communicate state back to Airflow, without requiring direct access to the metadata database.
- A metadata database, usually PostgreSQL or MySQL, which stores the state of tasks, Dags and variables.

Setting up a metadata database is described in [Set up a Database Backend](https://airflow.apache.org/docs/apache-airflow/stable/howto/set-up-database.html) and is required for Airflow to work.

## Optional components

Some Airflow components are optional and can enable better extensibility, scalability, and performance in your Airflow:
- Optional worker, which executes the tasks given to it by the scheduler. In the basic installation worker might be part of the scheduler not a separate component. It can be run as a long running process in the [CeleryExecutor](https://airflow.apache.org/docs/apache-airflow-providers-celery/stable/celery_executor.html), or as a POD in the [KubernetesExecutor](https://airflow.apache.org/docs/apache-airflow-providers-cncf-kubernetes/stable/kubernetes_executor.html).
- Optional triggerer, which executes deferred tasks in an asyncio event loop. In basic installation where deferred tasks are not used, a triggerer is not necessary. More about deferring tasks can be found in [Deferrable Operators & Triggers](https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/deferring.html). Note that [Human-in-the-loop](https://airflow.apache.org/docs/apache-airflow/stable/tutorial/hitl.html) tasks wait in the scheduler-managed awaiting_input state and do not use the triggerer.
- Optional folder of plugins. Plugins are a way to extend Airflow’s functionality (similar to installed packages). Plugins are read by the scheduler, Dag processor, triggerer and API server. More about plugins can be found in [Plugins](https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/plugins.html).
