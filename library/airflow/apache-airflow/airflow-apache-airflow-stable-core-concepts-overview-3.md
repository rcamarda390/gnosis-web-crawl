---
title: "Architecture Overview: Distributed Airflow architecture"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/overview.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Architecture Overview: Distributed Airflow architecture."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-overview.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-overview-2.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-overview-4.md
---

# Architecture Overview

> Source: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/overview.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Architecture Overview: Distributed Airflow architecture.

## Distributed Airflow architecture

This is the architecture of Airflow where components of Airflow are distributed among multiple machines and where various roles of users are introduced - Deployment Manager, Dag author, Operations User. You can read more about those various roles in the [Airflow Security Model](https://airflow.apache.org/docs/apache-airflow/stable/security/security_model.html).

In the case of a distributed deployment, it is important to consider the security aspects of the components. The API server does not have access to the Dag bundles directly. The code in the Code tab of the UI is read from the metadata database. The API server cannot execute any code submitted by the Dag author. It can only execute code that is installed as an installed package or plugin by the Deployment Manager. The Operations User only has access to the UI and can only trigger Dags and tasks, but cannot author Dags.

The Dag processor, and workers all need access to the Dag bundles. The scheduler and triggerer read from the metadata database and do not require direct access to Dag bundles. In a distributed deployment, the workers get a specific Dag bundle version defined by the scheduler when executing a task. Typical ways to configure DAG bundle backends are described in [Dag Bundles](https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/dag-bundles.html). Helm chart is one of the ways how to deploy Airflow in K8S cluster.

## Separate Dag processing architecture

The Dag processor is a required component in all Airflow 3 deployments. It always runs as a standalone process, ensuring the scheduler never has direct access to Dag bundles and cannot execute code provided by a Dag author. While Airflow does not yet support full multi-tenant features, this separation ensures that Dag author provided code is never executed in the context of the scheduler.

Note

When using the default local disk Dag bundle backend, which does not support versioning, there can be cases where the Dag processor and workers see different versions of a Dag until both catch up to the latest files. Versioned Dag bundle backends (such as Git) address this by allowing the scheduler to pin a specific bundle version when dispatching each task. If needed, the cadence of sync and scan of the Dag bundle can be configured.

## Task execution architecture

The diagrams above show how Airflow’s components are deployed. This section covers what you should expect to be running on a worker while tasks execute, so you can size workers for the memory and start-up cost that each concurrent task instance adds.

A worker never runs task code in its own process. For every task instance it starts a new subprocess, supervises it, and tears it down once the task instance finishes. That is true whatever language the task is written in — only the kind of subprocess differs:
- Python — a forked Python interpreter.
- Java — a brand-new JVM instance.
- Go — a brand-new process of the compiled task binary.

Nothing is pooled or reused between task instances, so N concurrent task instances cost N subprocesses plus anything the task code itself spawns. Sizing a worker therefore means budgeting for the peak number of task instances it runs at once, not for the worker process alone.

The worker process is also the only side that holds the task’s short-lived credentials and talks to the Execution API, so the subprocess running the task code never reaches the metadata database directly, in any language.

For how the worker drives each runtime internally — the wire protocol and sequence diagrams — see the [task execution architecture developer guide](https://github.com/apache/airflow/blob/main/contributing-docs/31_task_execution_architecture.rst).
